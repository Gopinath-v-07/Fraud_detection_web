#!/bin/bash
# Quick start script for Fraud Detection API

echo "================================"
echo "Fraud Detection API - Quick Start"
echo "================================"
echo ""

# Check if Python is installed
if ! command -v python &> /dev/null; then
    echo "❌ Python is not installed. Please install Python 3.8+"
    exit 1
fi

echo "✓ Python found: $(python --version)"
echo ""

# Check if pip is installed
if ! command -v pip &> /dev/null; then
    echo "❌ pip is not installed."
    exit 1
fi

echo "✓ pip found"
echo ""

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo "✓ Dependencies installed"
echo ""

# Check for model files
echo "🔍 Checking for model files..."
files=("isolation_forest.pkl.pkl" "xgboost_model.pkl.pkl" "scaler.pkl.pkl")
for file in "${files[@]}"; do
    if [ -f "$file" ]; then
        echo "✓ Found: $file"
    else
        echo "⚠ Missing: $file"
    fi
done

echo ""
echo "================================"
echo "✨ Ready to start!"
echo "================================"
echo ""
echo "To start the development server, run:"
echo "  python app.py"
echo ""
echo "Or for production with Gunicorn:"
echo "  gunicorn -w 4 -b 0.0.0.0:5000 app:app"
echo ""
echo "API will be available at: http://localhost:5000"
echo ""
