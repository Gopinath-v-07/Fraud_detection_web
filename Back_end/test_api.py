"""
Test file for Fraud Detection API
Run tests with: pytest test_api.py -v
"""

import pytest
import json
from app import app


@pytest.fixture
def client():
    """Create a test client"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


class TestHealthEndpoint:
    """Tests for health check endpoint"""

    def test_health_check(self, client):
        """Test health check endpoint"""
        response = client.get('/health')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'healthy'
        assert 'models_loaded' in data


class TestPredictionEndpoint:
    """Tests for prediction endpoint"""

    def test_predict_valid_input(self, client):
        """Test prediction with valid input"""
        payload = {
            'features': [0.5, 1000, 25.5, 0.2, 3, 0.8, 100, 0.1]
        }
        response = client.post(
            '/predict',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'prediction' in data
        assert 'probability' in data
        assert 'model' in data
        assert data['status'] == 'success'

    def test_predict_missing_features(self, client):
        """Test prediction with missing features field"""
        payload = {}
        response = client.post(
            '/predict',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 400
        data = json.loads(response.data)
        assert data['status'] == 'error'

    def test_predict_empty_features(self, client):
        """Test prediction with empty features list"""
        payload = {'features': []}
        response = client.post(
            '/predict',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 400

    def test_predict_non_numeric_features(self, client):
        """Test prediction with non-numeric features"""
        payload = {'features': [0.5, 'invalid', 25.5]}
        response = client.post(
            '/predict',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 400

    def test_predict_invalid_json(self, client):
        """Test prediction with invalid JSON"""
        response = client.post(
            '/predict',
            data='invalid json',
            content_type='application/json'
        )
        assert response.status_code == 400


class TestBatchPredictionEndpoint:
    """Tests for batch prediction endpoint"""

    def test_batch_predict_valid_input(self, client):
        """Test batch prediction with valid input"""
        payload = {
            'features': [
                [0.5, 1000, 25.5, 0.2, 3, 0.8, 100, 0.1],
                [0.3, 500, 15.0, 0.1, 2, 0.5, 50, 0.05]
            ]
        }
        response = client.post(
            '/batch-predict',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 200
        data = json.loads(response.data)
        assert len(data['predictions']) == 2
        assert data['total'] == 2
        assert data['status'] == 'complete'

    def test_batch_predict_empty_features(self, client):
        """Test batch prediction with empty features"""
        payload = {'features': []}
        response = client.post(
            '/batch-predict',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 400


class TestModelInfoEndpoint:
    """Tests for model info endpoint"""

    def test_model_info(self, client):
        """Test model info endpoint"""
        response = client.get('/models/info')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'models' in data
        assert data['status'] == 'success'


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
