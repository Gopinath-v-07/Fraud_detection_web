# Fraud Detection ML System - Backend API

A professional Flask-based REST API for real-time fraud detection using ensemble ML models (XGBoost + Isolation Forest).

## Features

✅ **Flask REST API** - Production-ready backend with CORS support  
✅ **Ensemble Models** - XGBoost + Isolation Forest for robust predictions  
✅ **Model Loading** - Automatic loading of pre-trained models and scalers  
✅ **Feature Scaling** - StandardScaler for normalize input features  
✅ **Real-time Predictions** - Fast inference on single/batch inputs  
✅ **Error Handling** - Comprehensive validation and error messages  
✅ **Health Checks** - Built-in monitoring endpoints  
✅ **Batch Processing** - Support for multiple predictions  
✅ **Production Ready** - Gunicorn-compatible WSGI application  

## File Structure

```
Back_end/
├── app.py                 # Main Flask application
├── model_loader.py        # ML model loading and inference
├── config.py              # Configuration management
├── requirements.txt       # Python dependencies
├── isolation_forest.pkl.pkl   # Pre-trained Isolation Forest model
├── xgboost_model.pkl.pkl      # Pre-trained XGBoost model
├── scaler.pkl.pkl         # Feature StandardScaler
└── README.md              # This file
```

## Setup Instructions

### 1. Install Dependencies

```bash
cd Back_end
pip install -r requirements.txt
```

Required packages:
- Flask 2.3.3 - Web framework
- Flask-CORS 4.0.0 - Cross-origin requests
- XGBoost 2.0.0 - ML model framework
- scikit-learn 1.3.0 - ML utilities
- numpy 1.24.3 - Numerical computing
- Gunicorn 21.2.0 - WSGI server

### 2. Verify Model Files

Ensure these files exist in the Back_end directory:
```
✓ isolation_forest.pkl.pkl
✓ xgboost_model.pkl.pkl
✓ scaler.pkl.pkl
```

### 3. Run Development Server

```bash
python app.py
```

Output:
```
✓ Models loaded successfully
🚀 Starting Fraud Detection API...
 * Running on http://0.0.0.0:5000
```

### 4. Run Production Server (Gunicorn)

```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## API Endpoints

### Health Check
**GET** `/health`

Check if API is running and models are loaded.

**Response (200):**
```json
{
  "status": "healthy",
  "service": "Fraud Detection API",
  "models_loaded": true
}
```

---

### Single Prediction
**POST** `/predict`

Get fraud detection prediction for a single transaction.

**Request:**
```json
{
  "features": [0.5, 1000, 25.5, 0.2, 3, ...]
}
```

**Response (200):**
```json
{
  "prediction": 1,
  "probability": 0.87,
  "model": "ensemble",
  "status": "success"
}
```

**Response (400):**
```json
{
  "error": "All values must be valid numbers",
  "status": "error"
}
```

---

### XGBoost Prediction
**POST** `/predict/xgboost`

Get prediction using XGBoost model only.

**Request:**
```json
{
  "features": [0.5, 1000, 25.5, 0.2, 3]
}
```

**Response (200):**
```json
{
  "prediction": 1,
  "probability": 0.92,
  "model": "xgboost",
  "status": "success"
}
```

---

### Isolation Forest Prediction
**POST** `/predict/isolation-forest`

Get prediction using Isolation Forest model only.

**Request:**
```json
{
  "features": [0.5, 1000, 25.5, 0.2, 3]
}
```

**Response (200):**
```json
{
  "prediction": 1,
  "probability": null,
  "model": "isolation_forest",
  "status": "success"
}
```

---

### Batch Predictions
**POST** `/batch-predict`

Process multiple predictions in one request.

**Request:**
```json
{
  "features": [
    [0.5, 1000, 25.5, 0.2, 3],
    [0.3, 500, 15.0, 0.1, 2],
    [0.8, 2000, 50.0, 0.5, 5]
  ]
}
```

**Response (200):**
```json
{
  "predictions": [
    {"prediction": 1, "probability": 0.87, "model": "ensemble", "status": "success"},
    {"prediction": 0, "probability": 0.12, "model": "ensemble", "status": "success"},
    {"prediction": 1, "probability": 0.95, "model": "ensemble", "status": "success"}
  ],
  "total": 3,
  "successful": 3,
  "status": "complete"
}
```

---

### Model Information
**GET** `/models/info`

Get information about loaded models.

**Response (200):**
```json
{
  "models": {
    "xgboost": {
      "loaded": true,
      "type": "XGBClassifier"
    },
    "isolation_forest": {
      "loaded": true,
      "type": "IsolationForest"
    },
    "scaler": {
      "loaded": true,
      "type": "StandardScaler"
    }
  },
  "status": "success"
}
```

---

## Prediction Output

### Prediction Field
- `0` = Normal transaction
- `1` = Fraudulent transaction

### Probability Field
- Range: 0.0 to 1.0
- Higher value = Higher fraud confidence
- `null` for Isolation Forest (anomaly score used)

### Model Field
- `"xgboost"` - XGBoost classifier
- `"isolation_forest"` - Isolation Forest detector
- `"ensemble"` - Weighted combination of both models

---

## Error Codes

| Code | Error | Cause |
|------|-------|-------|
| 400 | Missing required field | Missing `features` in request |
| 400 | Features must be list | `features` is not a list |
| 400 | All values must numeric | Non-numeric values in features |
| 404 | Endpoint not found | Invalid API endpoint |
| 500 | Prediction failed | Model inference error |

---

## Configuration

Edit environment variables in `config.py` or set via environment:

```bash
# Server
export FLASK_HOST=0.0.0.0
export FLASK_PORT=5000
export FLASK_ENV=production

# Model Path (optional)
export MODEL_PATH=/path/to/models
```

---

## Model Details

### XGBoost Model
- **Type**: Gradient Boosting Classifier
- **Output**: Class prediction + probability
- **Classes**: 0 (Normal), 1 (Fraud)
- **Input**: Scaled features

### Isolation Forest Model
- **Type**: Anomaly Detection
- **Output**: Anomaly score (-1 or 1)
- **Converted**: To 0 (Normal) or 1 (Fraud)
- **Input**: Scaled features

### StandardScaler
- **Type**: Feature Scaling (Standardization)
- **Formula**: (x - mean) / std_dev
- **Applied**: To all features before prediction

### Ensemble Strategy
- **Weights**: 70% XGBoost, 30% Isolation Forest
- **Decision Threshold**: 0.5
- **Output**: Weighted average probability

---

## Testing the API

### Using cURL

**Test Health:**
```bash
curl -X GET http://localhost:5000/health
```

**Test Prediction:**
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"features": [0.5, 1000, 25.5, 0.2, 3]}'
```

### Using Python

```python
import requests

# Test single prediction
response = requests.post(
    'http://localhost:5000/predict',
    json={'features': [0.5, 1000, 25.5, 0.2, 3]}
)
print(response.json())

# Test batch prediction
response = requests.post(
    'http://localhost:5000/batch-predict',
    json={
        'features': [
            [0.5, 1000, 25.5, 0.2, 3],
            [0.3, 500, 15.0, 0.1, 2]
        ]
    }
)
print(response.json())
```

---

## Performance Tips

1. **Batch Processing**: Use `/batch-predict` for multiple samples to improve throughput
2. **Connection Pooling**: Implement connection pooling in frontend for repeated requests
3. **Caching**: Cache predictions for identical feature sets
4. **Load Balancing**: Use Gunicorn with multiple workers for production

**Example Gunicorn with 4 workers:**
```bash
gunicorn -w 4 -b 0.0.0.0:5000 --timeout 120 app:app
```

---

## Docker Deployment

### Build Docker Image

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

### Build and Run

```bash
docker build -t fraud-detection-api .
docker run -p 5000:5000 fraud-detection-api
```

---

## Troubleshooting

### Models Not Loading
```
✗ Failed to load models: [Errno 2] No such file or directory
```
**Solution**: Ensure model files are in Back_end directory

### Connection Refused
```
Failed to connect to localhost:5000
```
**Solution**: 
1. Run `python app.py` in Back_end directory
2. Check if previous instance is running: `lsof -i :5000`
3. Kill process: `kill -9 <PID>`

### Feature Mismatch Error
```
Error scaling features: ...
```
**Solution**: Ensure number of features matches the model's expected input

### CORS Errors in Frontend
```
No 'Access-Control-Allow-Origin' header
```
**Solution**: Verify `Flask-CORS` is installed and CORS is enabled in app.py

---

## Frontend Integration

Connect the React frontend to this backend by updating the API endpoint in `App.js`:

```javascript
const response = await fetch('http://localhost:5000/predict', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({ features })
});
```

---

## License

MIT

## Support

For issues or questions, contact the development team.
