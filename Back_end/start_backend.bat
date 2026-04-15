@echo off
cd /d "C:\Users\GOPINATH V\OneDrive\Desktop\Transcation_frud_detection_model\Back_end"

REM Install dependencies
python -m pip install --upgrade pip
python -m pip install Flask Flask-CORS numpy scikit-learn xgboost Werkzeug gunicorn python-dotenv

REM Start the app
python app.py

pause
