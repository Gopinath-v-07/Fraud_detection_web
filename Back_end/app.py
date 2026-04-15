"""
Flask Backend for Fraud Detection ML System
Integrates with pre-trained ML models to provide real-time fraud predictions
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
import pickle
import os
import logging
from werkzeug.exceptions import BadRequest

from config import Config
from model_loader import ModelLoader

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Enable CORS for frontend communication
CORS(app, resources={r"/*": {"origins": "*"}})

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global model loader instance
model_loader = None


def initialize_models():
    """Initialize and load all ML models on startup"""
    global model_loader
    try:
        model_loader = ModelLoader(app.config['MODEL_PATH'])
        logger.info("✓ Models loaded successfully")
        return True
    except Exception as e:
        logger.warning(f"⚠ Warning loading models: {str(e)}")
        # Create a dummy loader that will handle missing models gracefully
        try:
            model_loader = ModelLoader(app.config['MODEL_PATH'])
            logger.info("⚠ Proceeding with partial model loading")
            return True
        except:
            logger.error(f"✗ Failed to initialize model loader: {str(e)}")
            return False


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'Fraud Detection API',
        'models_loaded': model_loader is not None
    }), 200


@app.route('/predict', methods=['POST'])
def predict():
    """
    Main prediction endpoint
    
    Expected JSON:
    {
        "features": [float, float, ...]
    }
    
    Returns:
    {
        "prediction": int (0 or 1),
        "probability": float (0.0 to 1.0),
        "model": string,
        "status": "success"
    }
    """
    try:
        # Validate request
        if not request.is_json:
            return jsonify({
                'error': 'Request must be JSON',
                'status': 'error'
            }), 400

        data = request.get_json()

        # Validate features field
        if 'features' not in data:
            return jsonify({
                'error': 'Missing required field: features',
                'status': 'error'
            }), 400

        features = data['features']

        # Validate features is a list
        if not isinstance(features, list):
            return jsonify({
                'error': 'Features must be a list of numbers',
                'status': 'error'
            }), 400

        # Validate features not empty
        if len(features) == 0:
            return jsonify({
                'error': 'Features list cannot be empty',
                'status': 'error'
            }), 400

        # Convert to numpy array and validate numeric values
        try:
            features_array = np.array(features, dtype=np.float32)
        except (ValueError, TypeError):
            return jsonify({
                'error': 'All features must be numeric values',
                'status': 'error'
            }), 400

        # Get prediction from ensemble
        prediction, probability, model_used = model_loader.predict_ensemble(features_array)

        return jsonify({
            'prediction': int(prediction),
            'probability': float(probability),
            'model': model_used,
            'status': 'success'
        }), 200

    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        return jsonify({
            'error': f'Prediction failed: {str(e)}',
            'status': 'error'
        }), 500


@app.route('/predict/xgboost', methods=['POST'])
def predict_xgboost():
    """
    XGBoost-specific prediction endpoint
    """
    try:
        if not request.is_json:
            return jsonify({'error': 'Request must be JSON'}), 400

        data = request.get_json()
        if 'features' not in data:
            return jsonify({'error': 'Missing required field: features'}), 400

        features = np.array(data['features'], dtype=np.float32)
        prediction, probability = model_loader.predict_xgboost(features)

        return jsonify({
            'prediction': int(prediction),
            'probability': float(probability),
            'model': 'xgboost',
            'status': 'success'
        }), 200

    except Exception as e:
        logger.error(f"XGBoost prediction error: {str(e)}")
        return jsonify({'error': str(e), 'status': 'error'}), 500


@app.route('/predict/isolation-forest', methods=['POST'])
def predict_isolation_forest():
    """
    Isolation Forest-specific prediction endpoint
    """
    try:
        if not request.is_json:
            return jsonify({'error': 'Request must be JSON'}), 400

        data = request.get_json()
        if 'features' not in data:
            return jsonify({'error': 'Missing required field: features'}), 400

        features = np.array(data['features'], dtype=np.float32)
        prediction = model_loader.predict_isolation_forest(features)

        return jsonify({
            'prediction': int(prediction),
            'probability': None,
            'model': 'isolation_forest',
            'status': 'success'
        }), 200

    except Exception as e:
        logger.error(f"Isolation Forest prediction error: {str(e)}")
        return jsonify({'error': str(e), 'status': 'error'}), 500


@app.route('/models/info', methods=['GET'])
def model_info():
    """Get information about loaded models"""
    try:
        info = model_loader.get_model_info()
        return jsonify({
            'models': info,
            'status': 'success'
        }), 200
    except Exception as e:
        return jsonify({'error': str(e), 'status': 'error'}), 500


@app.route('/batch-predict', methods=['POST'])
def batch_predict():
    """
    Batch prediction endpoint for multiple samples
    
    Expected JSON:
    {
        "features": [[float, ...], [float, ...], ...]
    }
    """
    try:
        if not request.is_json:
            return jsonify({'error': 'Request must be JSON'}), 400

        data = request.get_json()
        if 'features' not in data:
            return jsonify({'error': 'Missing required field: features'}), 400

        features_list = data['features']
        if not isinstance(features_list, list) or len(features_list) == 0:
            return jsonify({'error': 'Features must be a non-empty list'}), 400

        results = []
        for features in features_list:
            try:
                features_array = np.array(features, dtype=np.float32)
                prediction, probability, model = model_loader.predict_ensemble(features_array)
                results.append({
                    'prediction': int(prediction),
                    'probability': float(probability),
                    'model': model,
                    'status': 'success'
                })
            except Exception as e:
                results.append({
                    'error': str(e),
                    'status': 'error'
                })

        return jsonify({
            'predictions': results,
            'total': len(results),
            'successful': sum(1 for r in results if r['status'] == 'success'),
            'status': 'complete'
        }), 200

    except Exception as e:
        logger.error(f"Batch prediction error: {str(e)}")
        return jsonify({'error': str(e), 'status': 'error'}), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'error': 'Endpoint not found',
        'status': 'error'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({
        'error': 'Internal server error',
        'status': 'error'
    }), 500


if __name__ == '__main__':
    # Initialize models before starting server
    initialize_models()
    logger.info("🚀 Starting Fraud Detection API...")
    app.run(
        host=app.config['HOST'],
        port=app.config['PORT'],
        debug=app.config['DEBUG']
    )
