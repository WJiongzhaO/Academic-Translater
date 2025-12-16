@echo off
chcp 65001 >nul
echo Quick Start Academic Translator System (Development Environment)...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python not found, please install Python first
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Node.js not found, please install Node.js first
    pause
    exit /b 1
)

REM Install Python dependencies
echo Installing Python dependencies...
cd /d F:\academic-translator\services\coordinator && pip install -r requirements.txt
cd /d F:\academic-translator\services\text_translation_service && pip install -r requirements.txt
cd /d F:\academic-translator\services\image_translation_service && pip install -r requirements.txt
cd /d F:\academic-translator\services\term_service && pip install -r requirements.txt
cd /d F:\academic-translator\services\pdf_translation_service && pip install -r requirements.txt

REM Install frontend dependencies
echo Installing frontend dependencies...
cd /d F:\academic-translator\frontend && npm install

REM Start all services
echo Starting all services...
start "Coordinator Service" powershell -Command "cd F:\academic-translator\services\coordinator; python main.py"
start "Text Translation Service" powershell -Command "cd F:\academic-translator\services\text_translation_service; python -m app.main"
start "Image Translation Service" powershell -Command "cd F:\academic-translator\services\image_translation_service; python -m app.main"
start "Term Service" powershell -Command "cd F:\academic-translator\services\term_service; python -m app.main"
start "PDF Translation Service" powershell -Command "cd F:\academic-translator\services\pdf_translation_service; python -m app.main"
start "Frontend" powershell -Command "cd F:\academic-translator\frontend; npm run dev"

echo.
echo System startup completed!
echo Frontend URL: http://localhost:3000
echo API Docs URL: http://localhost:8000/docs
echo.
pause