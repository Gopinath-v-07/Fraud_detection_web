@echo off
REM Quick start script for Fraud Detection API (Windows)

echo ================================
echo Fraud Detection API - Quick Start
echo ================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed. Please install Python 3.8+
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo OK Python found: %PYTHON_VERSION%
echo.

REM Check if pip is installed
pip --version >nul 2>&1
if errorlevel 1 (
    echo Error: pip is not installed.
    exit /b 1
)

echo OK pip found
echo.

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

if errorlevel 1 (
    echo Error: Failed to install dependencies
    exit /b 1
)

echo OK Dependencies installed
echo.

REM Check for model files
echo Checking for model files...
if exist "isolation_forest.pkl.pkl" (
    echo OK Found: isolation_forest.pkl.pkl
) else (
    echo Warning: Missing: isolation_forest.pkl.pkl
)

if exist "xgboost_model.pkl.pkl" (
    echo OK Found: xgboost_model.pkl.pkl
) else (
    echo Warning: Missing: xgboost_model.pkl.pkl
)

if exist "scaler.pkl.pkl" (
    echo OK Found: scaler.pkl.pkl
) else (
    echo Warning: Missing: scaler.pkl.pkl
)

echo.
echo ================================
echo Ready to start!
echo ================================
echo.
echo To start the development server, run:
echo   python app.py
echo.
echo Or for production with Gunicorn:
echo   gunicorn -w 4 -b 0.0.0.0:5000 app:app
echo.
echo API will be available at: http://localhost:5000
echo.
pause
