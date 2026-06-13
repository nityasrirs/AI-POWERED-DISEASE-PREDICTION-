@echo off
REM Windows batch script to run the application

echo ===============================================
echo AI-Powered Multi-Disease Prediction System
echo ===============================================
echo.

REM Check if models exist
if not exist "models\heart_model.pkl" (
    echo Warning: Models not found!
    echo Please run: python train_all_models.py
    echo.
    pause
    exit /b 1
)

echo Starting Flask application...
echo.
echo Open your browser and navigate to:
echo http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.

python app.py

pause
