"""
Model Loader - Handles loading and managing ML models
Supports XGBoost and Isolation Forest for ensemble predictions
Falls back to MockPredictor if models fail to load
"""

import pickle
import numpy as np
import os
import logging
from mock_predictor import MockPredictor

logger = logging.getLogger(__name__)


class ModelLoader:
    """Load and manage ML models for fraud detection"""

    def __init__(self, model_path):
        """
        Initialize model loader
        
        Args:
            model_path: Directory containing model files
        """
        self.model_path = model_path
        self.scaler = None
        self.xgboost_model = None
        self.isolation_forest_model = None
        self.mock_predictor = None
        self.use_mock = False
        
        self._load_models()

    def _load_models(self):
        """Load all model files from disk"""
        try:
            # Load scaler
            scaler_path = os.path.join(self.model_path, 'scaler.pkl.pkl')
            if os.path.exists(scaler_path):
                try:
                    with open(scaler_path, 'rb') as f:
                        self.scaler = pickle.load(f, encoding='latin1')
                    logger.info("✓ Scaler loaded")
                except Exception as e:
                    logger.warning(f"⚠ Could not load scaler: {str(e)}")
            else:
                logger.warning(f"⚠ Scaler not found at {scaler_path}")

            # Load XGBoost model
            xgb_path = os.path.join(self.model_path, 'xgboost_model.pkl.pkl')
            if os.path.exists(xgb_path):
                try:
                    with open(xgb_path, 'rb') as f:
                        self.xgboost_model = pickle.load(f, encoding='latin1')
                    logger.info("✓ XGBoost model loaded")
                except Exception as e:
                    logger.warning(f"⚠ Could not load XGBoost model: {str(e)}")
            else:
                logger.warning(f"⚠ XGBoost model not found at {xgb_path}")

            # Load Isolation Forest model
            if_path = os.path.join(self.model_path, 'isolation_forest.pkl.pkl')
            if os.path.exists(if_path):
                try:
                    with open(if_path, 'rb') as f:
                        self.isolation_forest_model = pickle.load(f, encoding='latin1')
                    logger.info("✓ Isolation Forest model loaded")
                except Exception as e:
                    logger.warning(f"⚠ Could not load Isolation Forest model: {str(e)}")
            else:
                logger.warning(f"⚠ Isolation Forest model not found at {if_path}")


            # Always initialize mock predictor as fallback
            if not self.mock_predictor:
                self.mock_predictor = MockPredictor()
            
            # Check if we have any real models
            if not any([self.scaler, self.xgboost_model, self.isolation_forest_model]):
                logger.warning("⚠ No real models available, using Mock Predictor fallback")
                self.use_mock = True
                logger.info("✓ Mock Predictor activated - system ready for predictions")
            else:
                models_loaded = sum([self.scaler is not None, self.xgboost_model is not None, self.isolation_forest_model is not None])
                logger.info(f"✓ Real models available: {models_loaded} component(s) loaded")
                logger.info("✓ Mock Predictor available as emergency fallback")

        except Exception as e:
            logger.error(f"Unexpected error during model initialization: {str(e)}")
            logger.info("⚠ Initializing Mock Predictor")
            self.mock_predictor = MockPredictor()
            self.use_mock = True

    def _scale_features(self, features):
        """
        Scale features using the loaded scaler
        
        Args:
            features: numpy array of features
            
        Returns:
            Scaled features array
        """
        if self.scaler is None:
            logger.warning("No scaler available, returning raw features")
            return features

        try:
            # Ensure features are 2D for scaler
            if features.ndim == 1:
                features = features.reshape(1, -1)
            
            scaled = self.scaler.transform(features)
            return scaled.flatten() if scaled.shape[0] == 1 else scaled
            
        except Exception as e:
            logger.error(f"Error scaling features: {str(e)}")
            return features

    def predict_xgboost(self, features):
        """
        Make prediction using XGBoost model
        
        Args:
            features: numpy array of input features
            
        Returns:
            (prediction, probability) tuple
        """
        if self.xgboost_model is None:
            raise RuntimeError("XGBoost model not loaded")

        try:
            scaled_features = self._scale_features(features)
            
            # Ensure 2D shape for prediction
            if scaled_features.ndim == 1:
                scaled_features = scaled_features.reshape(1, -1)

            # Get prediction
            prediction = self.xgboost_model.predict(scaled_features)[0]
            
            # Get probability if available
            try:
                probabilities = self.xgboost_model.predict_proba(scaled_features)[0]
                probability = probabilities[1] if len(probabilities) > 1 else float(prediction)
            except:
                probability = float(prediction)

            return prediction, probability

        except Exception as e:
            logger.error(f"XGBoost prediction error: {str(e)}")
            raise

    def predict_isolation_forest(self, features):
        """
        Make prediction using Isolation Forest model
        
        Args:
            features: numpy array of input features
            
        Returns:
            prediction (1 for anomaly, -1 for normal)
        """
        if self.isolation_forest_model is None:
            raise RuntimeError("Isolation Forest model not loaded")

        try:
            scaled_features = self._scale_features(features)
            
            # Ensure 2D shape for prediction
            if scaled_features.ndim == 1:
                scaled_features = scaled_features.reshape(1, -1)

            # Isolation Forest returns -1 for anomalies, 1 for normal
            # Convert to 1 for fraud (anomaly), 0 for normal
            prediction = self.isolation_forest_model.predict(scaled_features)[0]
            
            # Convert: -1 (anomaly) -> 1 (fraud), 1 (normal) -> 0
            prediction = 1 if prediction == -1 else 0
            
            return prediction

        except Exception as e:
            logger.error(f"Isolation Forest prediction error: {str(e)}")
            raise

    def predict_ensemble(self, features):
        """
        Make prediction using ensemble of models
        Uses weighted average of XGBoost and Isolation Forest
        Falls back to MockPredictor if models unavailable
        
        Args:
            features: numpy array of input features
            
        Returns:
            (prediction, probability, model_name) tuple
        """
        try:
            xgb_available = self.xgboost_model is not None
            if_available = self.isolation_forest_model is not None

            # If no real models, use mock predictor
            if not (xgb_available or if_available):
                if self.use_mock and self.mock_predictor:
                    logger.info("Using Mock Predictor for prediction")
                    return self.mock_predictor.predict_ensemble(features)
                else:
                    raise RuntimeError("No models or mock predictor available")

            # If only one model available, use it
            if xgb_available and not if_available:
                pred, prob = self.predict_xgboost(features)
                return pred, prob, "xgboost"

            if if_available and not xgb_available:
                pred = self.predict_isolation_forest(features)
                return pred, 0.5, "isolation_forest"

            # Ensemble: Use weighted voting
            # Weight XGBoost higher as it provides better probability estimates
            xgb_pred, xgb_prob = self.predict_xgboost(features)
            if_pred = self.predict_isolation_forest(features)

            # Weighted ensemble (70% XGBoost, 30% Isolation Forest)
            ensemble_prob = (0.7 * xgb_prob) + (0.3 * float(if_pred))
            ensemble_pred = 1 if ensemble_prob >= 0.5 else 0

            return ensemble_pred, ensemble_prob, "ensemble"

        except Exception as e:
            logger.error(f"Ensemble prediction error: {str(e)}")
            # Try mock predictor as last resort
            if self.mock_predictor:
                logger.warning(f"Falling back to mock predictor: {str(e)}")
                return self.mock_predictor.predict_ensemble(features)
            raise

    def get_model_info(self):
        """Get information about loaded models"""
        info = {
            'xgboost': {
                'loaded': self.xgboost_model is not None,
                'type': str(type(self.xgboost_model).__name__) if self.xgboost_model else None
            },
            'isolation_forest': {
                'loaded': self.isolation_forest_model is not None,
                'type': str(type(self.isolation_forest_model).__name__) if self.isolation_forest_model else None
            },
            'scaler': {
                'loaded': self.scaler is not None,
                'type': str(type(self.scaler).__name__) if self.scaler else None
            },
            'mock_mode': self.use_mock
        }
        
        if self.use_mock:
            info['status'] = '⚠ FALLBACK MODE: Using Mock Predictor'
        
        return info
