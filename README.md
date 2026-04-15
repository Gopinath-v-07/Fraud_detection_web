# Fraud Detection ML System

A professional, production-ready fraud detection system combining React frontend with Flask backend and ensemble ML models (XGBoost + Isolation Forest).

## 🎯 Project Overview

This project provides a complete fraud detection solution with:
- **Frontend**: React UI for transaction feature input and real-time fraud predictions
- **Backend**: Flask REST API with ensemble ML models for fraud classification
- **Models**: XGBoost classifier + Isolation Forest anomaly detector
- **Full Integration**: Seamless communication between frontend and backend

## 📁 Project Structure

```
Transcation_frud_detection_model/
│
├── Front_end/                 # React Frontend Application
│   ├── src/
│   │   ├── App.js            # Main React component
│   │   ├── App.css           # Professional styling
│   │   └── index.js          # React entry point
│   ├── public/
│   │   └── index.html        # HTML template
│   ├── package.json          # NPM dependencies
│   ├── README.md             # Frontend documentation
│   └── .gitignore
│
├── Back_end/                  # Flask Backend API
│   ├── app.py                # Main Flask application
│   ├── model_loader.py       # ML model loading & inference
│   ├── config.py             # Configuration
│   ├── test_api.py           # API tests
│   ├── requirements.txt      # Python dependencies
│   ├── requirements-dev.txt  # Development dependencies
│   ├── isolation_forest.pkl.pkl   # Pre-trained model
│   ├── xgboost_model.pkl.pkl      # Pre-trained model
│   ├── scaler.pkl.pkl            # Feature scaler
│   ├── README.md             # Backend documentation
│   ├── quickstart.sh         # Linux/Mac quick start
│   ├── quickstart.bat        # Windows quick start
│   └── .gitignore
│
└── INTEGRATION_GUIDE.md       # Frontend-Backend integration guide

```

## 🚀 Quick Start

### Backend Setup (5 minutes)

```bash
cd Back_end

# Install Python dependencies
pip install -r requirements.txt

# Start the Flask server
python app.py

# Expected output:
# ✓ Models loaded successfully
# 🚀 Starting Fraud Detection API...
# * Running on http://0.0.0.0:5000
```

### Frontend Setup (5 minutes)

```bash
cd Front_end

# Install Node dependencies
npm install

# Start the React development server
npm start

# Browser opens automatically at http://localhost:3000
```

### Test the System

1. **Backend Health Check**:
   ```bash
   curl http://localhost:5000/health
   ```

2. **Test Prediction**:
   ```bash
   curl -X POST http://localhost:5000/predict \
     -H "Content-Type: application/json" \
     -d '{"features": [0.5, 1000, 25.5, 0.2, 3]}'
   ```

3. **Frontend**: Open http://localhost:3000 and try entering: `0.5, 1000, 25.5, 0.2, 3`

## 🎨 Frontend Features

### User Interface
- ✨ Modern gradient background
- 🎯 Centered card layout
- 📝 Textarea for comma-separated inputs
- 🔘 Predict and Clear buttons
- ⏳ Loading indicator with spinner
- 🎨 Color-coded results (Red/Green)
- 📱 Fully responsive design

### Functionality
- Input validation with error messages
- Real-time predictions via fetch API
- Confidence percentage display
- Error handling for network issues
- Clear, accessible UI

### Technology
- React 18+ (Hooks: useState)
- Pure CSS (no external UI libraries)
- Fetch API for backend communication
- Production-ready code structure

**[See Frontend README](Front_end/README.md)**

## 🤖 Backend Features

### REST API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check endpoint |
| POST | `/predict` | Single prediction (ensemble) |
| POST | `/predict/xgboost` | XGBoost-only prediction |
| POST | `/predict/isolation-forest` | Isolation Forest-only prediction |
| POST | `/batch-predict` | Multiple predictions |
| GET | `/models/info` | Model information |

### ML Models

1. **XGBoost Classifier**
   - Type: Gradient Boosting
   - Output: Class prediction (0/1) + probability
   - Performance: High accuracy, probability calibration

2. **Isolation Forest**
   - Type: Anomaly Detection
   - Output: Anomaly score (converted to 0/1)
   - Performance: Detects novel fraud patterns

3. **Ensemble Strategy**
   - Weighted voting: 70% XGBoost + 30% Isolation Forest
   - Decision threshold: 0.5
   - Output: Combined prediction with confidence

### Feature Processing

1. Input features received as JSON
2. Features scaled using StandardScaler
3. Models run inference
4. Results combined via weighted ensemble
5. Response with prediction + probability

**[See Backend README](Back_end/README.md)**

## 📊 API Request/Response Examples

### Single Prediction

**Request**:
```json
{
  "features": [0.5, 1000, 25.5, 0.2, 3]
}
```

**Response (Normal)**:
```json
{
  "prediction": 0,
  "probability": 0.15,
  "model": "ensemble",
  "status": "success"
}
```

**Response (Fraud)**:
```json
{
  "prediction": 1,
  "probability": 0.92,
  "model": "ensemble",
  "status": "success"
}
```

### Batch Prediction

**Request**:
```json
{
  "features": [
    [0.5, 1000, 25.5, 0.2, 3],
    [0.9, 3000, 80.0, 0.8, 10]
  ]
}
```

**Response**:
```json
{
  "predictions": [
    {"prediction": 0, "probability": 0.15, "model": "ensemble", "status": "success"},
    {"prediction": 1, "probability": 0.92, "model": "ensemble", "status": "success"}
  ],
  "total": 2,
  "successful": 2,
  "status": "complete"
}
```

## 🔗 Integration Flow

```
React Frontend (Port 3000)
        │
        │ POST /predict
        │ JSON: {"features": [...]}
        ▼
Flask Backend (Port 5000)
        │
        ├─ Validate Input
        ├─ Scale Features
        ├─ Run XGBoost Model
        ├─ Run Isolation Forest
        ├─ Ensemble Voting
        │
        ▼
        │ JSON Response
        │ {"prediction": 1, "probability": 0.87}
        ▼
React Frontend
        │
        ├─ Parse Response
        ├─ Display Alert
        │ 🚨 RED if fraud
        │ ✓ GREEN if normal
        │
        ▼
User sees prediction result
```

**[See Detailed Integration Guide](INTEGRATION_GUIDE.md)**

## 🛠️ Technology Stack

### Frontend
- React 18.2.0
- React DOM 18.2.0
- React Scripts 5.0.1
- Modern JavaScript (ES6+)
- CSS3 with animations

### Backend
- Flask 2.3.3
- Flask-CORS 4.0.0
- XGBoost 2.0.0
- scikit-learn 1.3.0
- NumPy 1.24.3
- Gunicorn 21.2.0 (production)

### Development
- Node.js 16+ (frontend)
- Python 3.8+ (backend)
- pip (package manager)
- npm (node package manager)

## 📝 Configuration

### Backend Environment Variables

Create `.env` file in `Back_end/` directory:
```bash
FLASK_HOST=0.0.0.0
FLASK_PORT=5000
FLASK_ENV=development
```

See `.env.example` for full configuration.

### Frontend Backend URL

Update in `Front_end/src/App.js`:
```javascript
const response = await fetch('http://localhost:5000/predict', {
```

## 🧪 Testing

### Backend Tests

```bash
cd Back_end

# Install dev dependencies
pip install -r requirements-dev.txt

# Run tests
pytest test_api.py -v

# With coverage
pytest test_api.py --cov
```

### Manual Testing

**Health Check**:
```bash
curl http://localhost:5000/health
```

**Test Prediction**:
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"features": [0.5, 1000, 25.5, 0.2, 3]}'
```

## 🚢 Production Deployment

### Backend (Gunicorn)

```bash
cd Back_end
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Frontend (Build & Deploy)

```bash
cd Front_end
npm run build
# Deploy 'build' folder to static hosting (Vercel, Netlify, etc.)
```

### Docker

```dockerfile
# Dockerfile for backend
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

## 📚 Documentation

- **[Frontend README](Front_end/README.md)** - Detailed frontend documentation
- **[Backend README](Back_end/README.md)** - Detailed backend API documentation
- **[Integration Guide](INTEGRATION_GUIDE.md)** - Complete integration walkthrough

## ⚠️ Error Handling

### Common Issues

**Backend won't start**:
```
✗ Failed to load models: [Errno 2] No such file or directory
```
→ Ensure `.pkl` files are in `Back_end/` directory

**Frontend can't connect**:
```
Unable to connect to the server. Please ensure the backend is running.
```
→ Start backend with `python app.py`

**Port already in use**:
```
Address already in use
```
→ Kill existing process: `lsof -i :5000` (Mac/Linux) or `netstat -ano | findstr :5000` (Windows)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📋 Feature Checklist

- ✅ React functional components with hooks
- ✅ Professional CSS styling (no UI libraries)
- ✅ Textarea for comma-separated input
- ✅ Loading indicator with spinner
- ✅ Color-coded results (Red/Green)
- ✅ Error handling and validation
- ✅ Fetch API integration
- ✅ Flask REST API backend
- ✅ XGBoost + Isolation Forest models
- ✅ Ensemble predictions with voting
- ✅ Feature scaling with StandardScaler
- ✅ CORS support
- ✅ Comprehensive documentation
- ✅ Production-ready code
- ✅ Responsive design

## 📄 License

MIT License - Free to use for personal and commercial projects

## 🆘 Support

For issues, questions, or suggestions:
1. Check the [Integration Guide](INTEGRATION_GUIDE.md)
2. Review the [Backend README](Back_end/README.md)
3. Review the [Frontend README](Front_end/README.md)
4. Check error logs (terminal output)

## 🎓 Learning Resources

- **React Documentation**: https://react.dev
- **Flask Documentation**: https://flask.palletsprojects.com
- **XGBoost Guide**: https://xgboost.readthedocs.io
- **Isolation Forest**: https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.IsolationForest.html

## 📈 Next Steps

1. **Customize Models**: Replace `.pkl` files with your trained models
2. **Adjust Thresholds**: Modify decision thresholds in `model_loader.py`
3. **Monitor Performance**: Log predictions for model monitoring
4. **Add Logging**: Integrate application logging
5. **Database Integration**: Add prediction history storage
6. **Authentication**: Add user authentication layer
7. **Real-time Alerts**: Send notifications for fraud detections

---

**Happy fraud detecting! 🚀**

*Last Updated: February 2026*
