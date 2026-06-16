@echo off
REM Create project directory structure

set BASEPATH=c:\Users\vaish\Downloads\LifeOs_ai_agent

REM Backend directories
mkdir "%BASEPATH%\backend\app\agents" 2>nul
mkdir "%BASEPATH%\backend\app\crews" 2>nul
mkdir "%BASEPATH%\backend\app\routes" 2>nul
mkdir "%BASEPATH%\backend\app\services" 2>nul
mkdir "%BASEPATH%\backend\app\models" 2>nul
mkdir "%BASEPATH%\backend\app\tools" 2>nul

REM Frontend directories
mkdir "%BASEPATH%\frontend\src\components" 2>nul
mkdir "%BASEPATH%\frontend\src\pages" 2>nul
mkdir "%BASEPATH%\frontend\src\store" 2>nul
mkdir "%BASEPATH%\frontend\src\services" 2>nul
mkdir "%BASEPATH%\frontend\src\composables" 2>nul
mkdir "%BASEPATH%\frontend\src\assets" 2>nul
mkdir "%BASEPATH%\frontend\src\utils" 2>nul

echo Directory structure created successfully!
