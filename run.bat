@echo off
echo Starting HackTheAI Preliminary API Server...
echo.

REM Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python not found. Please install Python or use Docker.
    echo.
    echo Using Docker instead...
    docker-compose up --build
    pause
    exit /b
)

REM Install dependencies if requirements.txt exists
if exist requirements.txt (
    echo Installing dependencies...
    pip install -r requirements.txt
    echo.
)

REM Start the API server
echo Starting API server on http://localhost:8000
echo Press Ctrl+C to stop the server
echo.
python main.py

pause