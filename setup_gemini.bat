@echo off
REM LifeOS AI - Gemini Migration Setup Script
REM This script helps you set up Gemini API with LifeOS

setlocal enabledelayedexpansion

echo.
echo ==================== LifeOS AI - Gemini Setup ====================
echo.
echo This script will help you set up the Gemini API for LifeOS AI
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✓ Python detected
echo.

REM Step 1: Install dependencies
echo Step 1: Installing dependencies...
echo Please wait, this may take a minute...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    echo Try running: pip install -r requirements.txt
    pause
    exit /b 1
)
echo ✓ Dependencies installed
echo.

REM Step 2: Check .env file
echo Step 2: Checking .env configuration...
if not exist .env (
    echo Creating .env file from .env.example...
    copy .env.example .env
)

if exist .env (
    echo ✓ .env file exists
    echo.
    echo IMPORTANT: Update your .env file with your Gemini API key!
    echo.
    echo 1. Get API key from: https://makersuite.google.com/app/apikey
    echo 2. Open .env in a text editor
    echo 3. Replace: GEMINI_API_KEY=your-gemini-api-key-here
    echo    With:     GEMINI_API_KEY=AIza_YOUR_ACTUAL_KEY_HERE
    echo 4. Save the file
    echo.
) else (
    echo ERROR: Could not create .env file
    pause
    exit /b 1
)

REM Step 3: Final verification
echo Step 3: Verifying setup...
python -c "import google.generativeai" 2>nul
if errorlevel 1 (
    echo ERROR: google-generativeai not installed properly
    echo Try: pip install google-generativeai==0.3.0
    pause
    exit /b 1
)
echo ✓ Gemini API library loaded successfully
echo.

echo ==================== Setup Complete! ====================
echo.
echo ✓ All dependencies installed
echo ✓ .env file ready for configuration
echo ✓ Gemini library verified
echo.
echo NEXT STEPS:
echo 1. Get your Gemini API key: https://makersuite.google.com/app/apikey
echo 2. Edit .env file and add your key
echo 3. Run: python main.py
echo 4. Test: http://localhost:8000/api-status
echo.
echo Need help? See GEMINI_API_SETUP.md or MIGRATION_SUMMARY.md
echo.
pause
