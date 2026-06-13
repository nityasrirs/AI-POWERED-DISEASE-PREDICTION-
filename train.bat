@echo off
REM Windows batch script to train all models

echo ===============================================
echo Training Machine Learning Models
echo ===============================================
echo.
echo This will take approximately 3-5 minutes...
echo.

python train_all_models.py

echo.
echo ===============================================
pause
