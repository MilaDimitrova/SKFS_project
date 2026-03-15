@echo off
title YOLO11 Project Setup
echo [1/3] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH.
    pause
    exit /b
)
echo [2/3] Installing/Updating pip...
python -m pip install --upgrade pip
echo [3/3] Installing project dependencies (ultralytics, opencv)...
pip install -r requirements.txt
echo.
echo Setup finished successfully!
pause