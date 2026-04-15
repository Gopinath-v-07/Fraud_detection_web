# Integration Guide - Frontend & Backend

Complete guide for integrating the React frontend with the Flask backend for the Fraud Detection ML System.

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    React Frontend (Port 3000)               │
│                  - User Interface                           │
│                  - Feature Input                            │
│                  - Result Display                           │
└────────────────────────┬────────────────────────────────────┘
                         │
                    HTTP POST
                  /predict endpoint
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    Flask Backend (Port 5000)                │
│  ┌─────────────────────────────────────────────────────┐   │
│  │             Request Processing                      │   │
│  │  - Validate input                                   │   │
│  │  - Parse features                                   │   │
│  │  - Scale features                                   │   │
│  └─────────────────────────────────────────────────────┘   │
│                         │                                    │
│                         ▼                                    │
│  ┌─────────────────────────────────────────────────────┐   │
│  │           Model Inference                           │   │
│  │  ┌──────────────────┐  ┌──────────────────────┐   │   │
│  │  │ XGBoost Model    │  │ Isolation Forest     │   │   │
│  │  │ - Classification │  │ - Anomaly Detection  │   │   │
│  │  │ - Probability    │  │ - Score (converted)  │   │   │
│  │  └──────────────────┘  └──────────────────────┘   │   │
│  │           │                      │                 │   │
│  │           └──────────┬───────────┘                 │   │
│  │                      │                             │   │
│  │            ┌─────────▼────────┐                   │   │
│  │            │ Ensemble Logic   │                   │   │
│  │            │ (Weighted Vote)  │                   │   │
│  │            └─────────┬────────┘                   │   │
│  └─────────────┬────────────────────────────────────┘   │
│                │                                        │
│                ▼                                        │
│  ┌─────────────────────────────────────────────────────┐   │
│  │        Response Generation                          │   │
│  │  - Prediction (0/1)                                 │   │
│  │  - Probability (0.0-1.0)                            │   │
│  │  - Model used                                       │   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                         │
                   JSON Response
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    React Frontend (Port 3000)               │
│                  - Parse Response                          │
│                  - Display Result                          │
│                  - Color-coded Alert                       │
└─────────────────────────────────────────────────────────────┘
```

## Setup Workflow

### Step 1: Backend Setup

```bash
cd Back_end

# Install dependencies
pip install -r requirements.txt

# Verify model files exist
ls -la *.pkl.pkl
# Expected:
# - isolation_forest.pkl.pkl
# - xgboost_model.pkl.pkl
# - scaler.pkl.pkl

# Start backend server
python app.py
# Output: 🚀 Starting Fraud Detection API... Running on http://0.0.0.0:5000
```

### Step 2: Frontend Setup

```bash
cd Front_end

# Install dependencies
npm install

# Start frontend development server
npm start
# Output: Compiled successfully! Running on http://localhost:3000
```

### Step 3: Test Connection

1. Open browser: `http://localhost:3000`
2. Check browser console for any errors
3. Enter test features: `0.5, 1000, 25.5, 0.2, 3`
4. Click "Predict"
5. Should see result in green/red alert

## API Flow Diagram

```
Frontend Request:
┌────────────────────────────────┐
│ User Input: "0.5, 1000, 25.5" │
└────────────┬───────────────────┘
             │
             ▼
┌────────────────────────────────┐
│ Parse & Validate               │
│ Error check for non-numeric    │
└────────────┬───────────────────┘
             │
             ▼
┌────────────────────────────────────────┐
│ POST /predict                          │
│ {                                      │
│   "features": [0.5, 1000, 25.5]       │
│ }                                      │
└────────────┬───────────────────────────┘
             │
      HTTP TRANSFER
             │
             ▼
┌────────────────────────────────┐
│ Backend: Parse JSON            │
│ Validate features              │
└────────────┬───────────────────┘
             │
             ▼
┌────────────────────────────────┐
│ Scale Features                 │
│ Using StandardScaler           │
└────────────┬───────────────────┘
             │
             ▼
┌────────────────────────────────┐
│ Run Models:                    │
│ - XGBoost: 87% fraud          │
│ - Isolation Forest: fraud      │
└────────────┬───────────────────┘
             │
             ▼
┌────────────────────────────────┐
│ Ensemble Voting                │
│ (70% XGBoost + 30% IF)         │
│ Result: 1 (fraud), 0.87        │
└────────────┬───────────────────┘
             │
             ▼
┌────────────────────────────────────────┐
│ Response JSON                          │
│ {                                      │
│   "prediction": 1,                     │
│   "probability": 0.87,                 │
│   "model": "ensemble",                 │
│   "status": "success"                  │
│ }                                      │
└────────────┬───────────────────────────┘
             │
      HTTP TRANSFER
             │
             ▼
┌────────────────────────────────────────┐
│ Frontend: Receive Response             │
│ Check prediction value                 │
└────────────┬───────────────────────────┘
             │
             ▼
┌────────────────────────────────────────┐
│ Display Result                         │
│ If prediction = 1: RED alert "🚨 FRAUD" │
│ If prediction = 0: GREEN alert "✓ OK"   │
│ Show confidence: 87%                   │
└────────────────────────────────────────┘
```

## Error Handling Flow

```
Frontend → Backend Request
     │
     ▼
┌─────────────────────────────┐
│ Backend Error Handling      │
└──────────┬──────────────────┘
           │
      ┌────┴────────┬──────────┬──────────┐
      │             │          │          │
      ▼             ▼          ▼          ▼
   Missing    Non-numeric  Server   Network
   Fields      Values      Error      Error
      │             │          │          │
      ├─────────────┼──────────┼──────────┤
      │             │          │          │
      ▼             ▼          ▼          ▼
   400 Status  400 Status  500 Status  Connection
                                       Failed
      │             │          │          │
      └─────────────┴──────────┴──────────┘
                    │
                    ▼
            └─────────────────────────┐
            │ Frontend: Show Error    │
            │ Display warning alert   │
            │ Let user retry          │
            └─────────────────────────┘
```

## Feature Flow Example

### Normal Transaction Input
```
User enters: 0.3, 500, 15.0, 0.1, 2

Frontend:
1. Split by comma
2. Convert to numbers
3. Validate: All numeric ✓
4. Send JSON to backend

Backend:
1. Receive JSON
2. Parse features: [0.3, 500.0, 15.0, 0.1, 2.0]
3. Scale using StandardScaler
4. Run XGBoost: 15% probability
5. Run Isolation Forest: Normal
6. Ensemble: 0.15 probability
7. Decision: prediction=0 (Normal)

Frontend:
8. Receive: prediction=0, probability=0.15
9. Display: ✓ GREEN alert "NORMAL TRANSACTION"
10. Show: Confidence: 15%
```

### Fraud Transaction Input
```
User enters: 0.9, 3000, 80.0, 0.8, 10

Frontend:
1. Split by comma
2. Convert to numbers
3. Validate: All numeric ✓
4. Send JSON to backend

Backend:
1. Receive JSON
2. Parse features: [0.9, 3000.0, 80.0, 0.8, 10.0]
3. Scale using StandardScaler
4. Run XGBoost: 92% probability
5. Run Isolation Forest: Anomaly
6. Ensemble: 0.92 probability
7. Decision: prediction=1 (Fraud)

Frontend:
8. Receive: prediction=1, probability=0.92
9. Display: 🚨 RED alert "FRAUD DETECTED"
10. Show: Confidence: 92%
```

## File Connections

```
Front_end/
├── App.js ────────────────────┐
│   - Makes fetch() call        │
│   - Endpoint: POST /predict   │
│   - Parses response           │
├── App.css                     │
│   - Styles result alerts      │
│   - Red for fraud             │
│   - Green for normal          │
└── public/index.html           │
                                │
Back_end/                       │
├── app.py ◄──────────────────┘
│   - Receives POST /predict
│   - Validates input
│   - Calls model_loader.py
├── model_loader.py
│   - Loads .pkl models
│   - Scales features
│   - Returns prediction
├── config.py
│   - Port: 5000
│   - CORS enabled
├── isolation_forest.pkl.pkl
│   - Anomaly detection model
├── xgboost_model.pkl.pkl
│   - Binary classifier
└── scaler.pkl.pkl
    - Feature scaling
```

## Testing the Integration

### Using Frontend UI
1. Start backend: `python app.py`
2. Start frontend: `npm start`
3. Enter features: `0.5, 1000, 25.5, 0.2, 3`
4. Click "Predict"
5. See result displayed

### Using Backend Direct (cURL)
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"features": [0.5, 1000, 25.5, 0.2, 3]}'
```

### Using Frontend with Console
```javascript
// Open browser console (F12) and run:
fetch('http://localhost:5000/predict', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({features: [0.5, 1000, 25.5, 0.2, 3]})
})
.then(r => r.json())
.then(d => console.log(d))
```

## Troubleshooting Integration

### Frontend Cannot Connect to Backend

**Symptom**: "Unable to connect to the server" message

**Checklist**:
1. ✓ Is backend running? (`python app.py`)
2. ✓ Is backend on port 5000? (Check terminal)
3. ✓ Is CORS enabled? (Check app.py has `CORS(app)`)
4. ✓ Is firewall blocking? (Disable or allow port 5000)

**Solution**:
```bash
# Terminal 1
cd Back_end
python app.py

# Terminal 2
cd Front_end
npm start

# Browser
# Navigate to http://localhost:3000
```

### Wrong Prediction Results

**Symptom**: Predictions don't match expected results

**Checklist**:
1. ✓ Model files loaded? (Check startup logs)
2. ✓ Correct feature count? (Model expects N features)
3. ✓ Features in correct order? (Match training data)
4. ✓ Feature scaling applied? (Check StandardScaler in backend)

**Debug**:
```bash
# Check model info
curl http://localhost:5000/models/info

# Test with known features
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"features": [0.5, 1000, 25.5, 0.2, 3]}'
```

### CORS Errors

**Error**: "Access to XMLHttpRequest blocked by CORS policy"

**Solution**: Verify CORS is enabled in app.py:
```python
from flask_cors import CORS
CORS(app, resources={r"/*": {"origins": "*"}})
```

### Connection Refused

**Error**: "Failed to fetch" or "ECONNREFUSED"

**Solution**:
1. Ensure backend is running
2. Check port 5000 is not in use:
   ```bash
   # Windows
   netstat -ano | findstr :5000
   
   # Linux/Mac
   lsof -i :5000
   ```

## Performance Tips

### Batch Predictions
Use batch endpoint for multiple predictions:
```javascript
fetch('http://localhost:5000/batch-predict', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    features: [
      [0.5, 1000, 25.5, 0.2, 3],
      [0.3, 500, 15.0, 0.1, 2],
      [0.9, 3000, 80.0, 0.8, 10]
    ]
  })
})
```

### Caching Results
Implement caching for identical feature sets:
```javascript
const predictionCache = {};

const predict = async (features) => {
  const key = features.toString();
  if (predictionCache[key]) {
    return predictionCache[key];  // Return cached result
  }
  
  const response = await fetch('http://localhost:5000/predict', {
    // ... fetch code
  });
  
  const result = await response.json();
  predictionCache[key] = result;
  return result;
};
```

### Production Deployment

**Backend**:
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

**Frontend**:
```bash
npm run build
# Deploy 'build' folder to static hosting
```

**Then connect them**:
- Update API endpoint in App.js to production URL
- Deploy frontend to same domain or add CORS headers

## Support & Next Steps

1. **Monitor predictions**: Log results for model improvements
2. **Retrain models**: Update .pkl files as new data arrives
3. **A/B testing**: Compare with other models
4. **Alerts**: Send notifications for high-confidence fraud detections
5. **Metrics**: Track precision, recall, and false positives
