@echo off
REM LifeOS AI - Post-Download Setup Script for Windows
REM Run this after extracting the project

setlocal enabledelayedexpansion

echo.
echo ========================================
echo  LifeOS AI - Windows Setup Script
echo ========================================
echo.

set BASEPATH=%~dp0

REM Create directories
echo Creating directory structure...
mkdir "%BASEPATH%backend\app\agents" 2>nul
mkdir "%BASEPATH%backend\app\crews" 2>nul
mkdir "%BASEPATH%backend\app\routes" 2>nul
mkdir "%BASEPATH%backend\app\services" 2>nul
mkdir "%BASEPATH%backend\app\models" 2>nul
mkdir "%BASEPATH%backend\app\tools" 2>nul

mkdir "%BASEPATH%frontend\src\components" 2>nul
mkdir "%BASEPATH%frontend\src\pages" 2>nul
mkdir "%BASEPATH%frontend\src\store" 2>nul
mkdir "%BASEPATH%frontend\src\services" 2>nul
mkdir "%BASEPATH%frontend\src\composables" 2>nul
mkdir "%BASEPATH%frontend\src\assets" 2>nul
mkdir "%BASEPATH%frontend\src\utils" 2>nul

echo [OK] Directories created

REM Create .env if missing
if not exist "%BASEPATH%.env" (
  echo Creating .env file...
  copy "%BASEPATH%.env.example" "%BASEPATH%.env"
  echo [OK] .env created - please add your OPENAI_API_KEY
) else (
  echo [OK] .env already exists
)

REM Create Python venv
if not exist "%BASEPATH%venv" (
  echo.
  echo Creating Python virtual environment...
  cd /d "%BASEPATH%"
  python -m venv venv
  
  echo Installing Python dependencies...
  call venv\Scripts\activate.bat
  python -m pip install --upgrade pip
  pip install -r requirements.txt
  echo [OK] Python setup complete
) else (
  echo [OK] Virtual environment already exists
)

REM Setup Node modules
echo.
echo Setting up frontend...
cd /d "%BASEPATH%frontend"

if not exist "node_modules" (
  echo Installing Node dependencies...
  call npm install
  echo [OK] Frontend dependencies installed
) else (
  echo [OK] Node modules already exist
)

REM Done
echo.
echo ==========================================
echo [✓] Setup Complete!
echo ==========================================
echo.
echo Backend:
echo   cd %BASEPATH%
echo   venv\Scripts\activate.bat
echo   python main.py
echo   goto http://localhost:8000
echo.
echo Frontend (new terminal):
echo   cd %BASEPATH%frontend
echo   npm run dev
echo   goto http://localhost:5173
echo.
echo Try this message:
echo   "I have exams next week, poor sleep, gym issues, and too many assignments"
echo.
echo Documentation:
echo   - README.md - Overview
echo   - QUICKSTART.md - 5-minute setup
echo   - ARCHITECTURE.md - Technical guide
echo   - DEPLOYMENT.md - Production setup
echo.
echo ==========================================
echo.

pause
