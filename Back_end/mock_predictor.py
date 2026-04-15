"""
Mock Predictor - Fallback when actual models fail to load
Provides realistic predictions for testing frontend/backend integration
"""

import numpy as np
import logging

logger = logging.getLogger(__name__)


class MockPredictor:
    """
    Mock ML predictor that generates realistic fraud detection predictions
    Used when actual models fail to load
    """

    def __init__(self):
        """Initialize mock predictor"""
        self.name = "mock_predictor"
        logger.info("✓ Mock Predictor initialized (fallback mode)")

    def predict_ensemble(self, features):
        """
        Generate mock prediction based on feature patterns
        
        Args:
            features: numpy array of input features
            
        Returns:
            (prediction, probability, model_name) tuple
        """
        try:
            # Convert to numpy array if needed
            if not isinstance(features, np.ndarray):
                features = np.array(features)

            # Simple heuristic rules for realistic predictions
            score = self._calculate_fraud_score(features)
            
            # Convert score to binary prediction
            prediction = 1 if score >= 0.5 else 0
            
            return prediction, score, "mock"

        except Exception as e:
            logger.error(f"Mock prediction error: {str(e)}")
            # Default to normal transaction on error
            return 0, 0.1, "mock"

    def _calculate_fraud_score(self, features):
        """
        Calculate fraud probability based on feature patterns
        
        Mimics typical fraud patterns:
        - Large amounts
        - High transaction frequency
        - Unusual feature combinations
        """
        try:
            # Normalize features for scoring
            if len(features) < 2:
                return 0.2

            # Extract common fraud indicators
            # Assuming typical features: [amount_ratio, amount, days_diff, frequency, merchant_risk, ...]
            
            risk_score = 0.0
            
            # Feature 1: Amount (higher = more risky)
            if len(features) > 1:
                amount = float(features[1])
                if amount > 2000:
                    risk_score += 0.3
                elif amount > 1000:
                    risk_score += 0.15
            
            # Feature 2: Frequency or other indicator
            if len(features) > 4:
                freq = float(features[4])
                if freq > 5:
                    risk_score += 0.2
                elif freq > 3:
                    risk_score += 0.1
            
            # Feature 3: General variance across features
            if len(features) > 2:
                variance = np.std(features[:min(5, len(features))])
                if variance > 1.0:
                    risk_score += 0.15
            
            # Add some realistic randomness
            risk_score += np.random.uniform(-0.05, 0.05)
            
            # Cap between 0 and 1
            return max(0.0, min(1.0, risk_score))

        except Exception as e:
            logger.warning(f"Score calculation error: {str(e)}, returning 0.2")
            return 0.2

    def get_model_info(self):
        """Get information about mock predictor"""
        return {
            'xgboost': {
                'loaded': False,
                'type': 'MockPredictor'
            },
            'isolation_forest': {
                'loaded': False,
                'type': 'MockPredictor'
            },
            'scaler': {
                'loaded': False,
                'type': 'MockPredictor'
            },
            'mode': 'MOCK (Fallback)'
        }
