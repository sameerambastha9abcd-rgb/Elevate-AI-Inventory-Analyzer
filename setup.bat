@echo off
REM Setup script for the project (Windows version)

echo.
echo ==========================================
echo Azure Text Analytics Setup
echo ==========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH
    exit /b 1
)

echo Python found: 
python --version
echo.

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Error: Failed to install dependencies
    exit /b 1
)
echo Dependencies installed
echo.

REM Check for .env file
if not exist .env (
    echo Environment file not found
    echo Creating .env from .env.example...
    copy .env.example .env
    echo .env file created
    echo.
    echo IMPORTANT: Please edit .env and add your Azure credentials:
    echo   - AZURE_LANGUAGE_KEY: Your Azure Text Analytics key
    echo   - AZURE_ENDPOINT: Your Azure endpoint URL
    echo.
) else (
    echo .env file found
    echo.
)

REM Optional: Run tests
echo Running tests...
pytest tests/ -v
if %errorlevel% neq 0 (
    echo Some tests failed, but setup is complete
)

echo.
echo ==========================================
echo Setup Complete!
echo ==========================================
echo.
echo To run the demo:
echo   python demo_sentiment_analyzer.py
echo.
echo To run with real Azure credentials:
echo   python sentiment_analyzer.py
echo.
pause
