@echo off
REM ========================================
REM Launch LifeOS Ollama Copilot
REM ========================================

echo.
echo ╔═════════════════════════════════════╗
echo ║   🤖 LifeOS Ollama Copilot         ║
echo ║   Launching Local AI Assistant     ║
echo ╚═════════════════════════════════════╝
echo.

REM Check if Ollama is running
echo [1/4] Checking Ollama server...
timeout /t 1 /nobreak >nul

where ollama >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Ollama not found in PATH
    echo.
    echo Please install Ollama from: https://ollama.ai
    echo Then add it to your PATH
    pause
    exit /b 1
)

echo ✅ Ollama found

REM Start Ollama if not running
echo.
echo [2/4] Starting Ollama server...
start "Ollama Server" ollama serve

REM Wait for Ollama to start
timeout /t 3 /nobreak >nul

REM Pull llama2 model if needed
echo.
echo [3/4] Ensuring llama2 model is available...
ollama list | findstr "llama2" >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo 📥 Downloading llama2 model (first time only, may take time)...
    call ollama pull llama2
)

echo ✅ llama2 model ready

REM Install dependencies
echo.
echo [4/4] Installing Python dependencies...
python -m pip install -r requirements.txt -q >nul 2>&1

if %ERRORLEVEL% NEQ 0 (
    echo ⚠️  Installing dependencies...
    python -m pip install -r requirements.txt
)

echo ✅ Dependencies installed

REM Launch the copilot
echo.
echo ╔═════════════════════════════════════╗
echo ║   🚀 Starting LifeOS Backend       ║
echo ║   API: http://localhost:8000       ║
echo ║   Ollama: http://localhost:11434   ║
echo ╚═════════════════════════════════════╝
echo.

python main.py

pause
