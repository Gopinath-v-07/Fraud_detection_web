import React, { useState } from 'react';
import './App.css';

const App = () => {
  const [input, setInput] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleInputChange = (e) => {
    setInput(e.target.value);
    setError(null);
  };

  const validateInput = (value) => {
    if (!value.trim()) {
      setError('Please enter comma-separated numeric values');
      return false;
    }

    const values = value.split(',').map((val) => val.trim());
    
    if (values.some((val) => val === '' || isNaN(val))) {
      setError('All values must be valid numbers separated by commas');
      return false;
    }

    return true;
  };

  const handlePredict = async () => {
    if (!validateInput(input)) return;

    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const features = input.split(',').map((val) => parseFloat(val.trim()));

      const response = await fetch('http://localhost:5000/predict', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ features }),
      });

      if (!response.ok) {
        throw new Error(`Server error: ${response.status}`);
      }

      const data = await response.json();

      if (data.error) {
        setError(data.error);
      } else {
        setResult({
          prediction: data.prediction,
          probability: data.probability || null,
        });
      }
    } catch (err) {
      setError(
        err.message === 'Failed to fetch'
          ? 'Unable to connect to the server. Please ensure the backend is running.'
          : `Error: ${err.message}`
      );
    } finally {
      setLoading(false);
    }
  };

  const handleClear = () => {
    setInput('');
    setResult(null);
    setError(null);
  };

  const isFraud = result?.prediction === 1 || result?.prediction === 'fraud';

  return (
    <div className="app-container">
      <div className="card">
        <h1 className="title">Fraud Detection System</h1>
        <p className="subtitle">
          Enter comma-separated transaction features to detect fraud
        </p>

        <div className="form-group">
          <label htmlFor="input" className="label">
            Transaction Features:
          </label>
          <textarea
            id="input"
            className="textarea"
            placeholder="Example: 0.5, 1000, 25.5, 0.2, 3"
            value={input}
            onChange={handleInputChange}
            disabled={loading}
            rows={4}
          />
          <p className="help-text">
            Enter numeric values separated by commas. Ensure you have the correct
            number of features matching your model.
          </p>
        </div>

        {error && (
          <div className="alert alert-error">
            <span className="alert-icon">⚠</span>
            {error}
          </div>
        )}

        {result && (
          <div className={`alert ${isFraud ? 'alert-fraud' : 'alert-normal'}`}>
            <span className="alert-icon">{isFraud ? '🚨' : '✓'}</span>
            <div className="result-content">
              <p className="result-label">
                Classification: <strong>{isFraud ? 'FRAUD DETECTED' : 'NORMAL TRANSACTION'}</strong>
              </p>
              {result.probability !== null && (
                <p className="result-probability">
                  Confidence: {(result.probability * 100).toFixed(2)}%
                </p>
              )}
            </div>
          </div>
        )}

        <div className="button-group">
          <button
            className="btn btn-primary"
            onClick={handlePredict}
            disabled={loading || !input.trim()}
          >
            {loading ? (
              <>
                <span className="spinner"></span>
                Analyzing...
              </>
            ) : (
              'Predict'
            )}
          </button>
          <button
            className="btn btn-secondary"
            onClick={handleClear}
            disabled={loading}
          >
            Clear
          </button>
        </div>

        <div className="footer">
          <p>Backend URL: http://localhost:5000</p>
        </div>
      </div>
    </div>
  );
};

export default App;
