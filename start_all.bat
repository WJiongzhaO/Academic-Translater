@echo off
chcp 65001 >nul
echo Starting Academic Translator System...
echo.

echo 1. Starting Coordinator Service (Port: 8000)
start "Coordinator Service" powershell -Command "cd F:\academic-translator\services\coordinator; python main.py"

echo 2. Starting Text Translation Service (Port: 8001)
start "Text Translation Service" powershell -Command "cd F:\academic-translator\services\text_translation_service; python -m app.main"

echo 3. Starting Image Translation Service (Port: 8002)
start "Image Translation Service" powershell -Command "cd F:\academic-translator\services\image_translation_service; python -m app.main"

echo 4. Starting Term Service (Port: 8003)
start "Term Service" powershell -Command "cd F:\academic-translator\services\term_service; python -m app.main"

echo 5. Starting PDF Translation Service (Port: 8004)
start "PDF Translation Service" powershell -Command "cd F:\academic-translator\services\pdf_translation_service; python -m app.main"

echo 6. Starting Frontend Service (Port: 3000)
start "Frontend" powershell -Command "cd F:\academic-translator\frontend; npm run dev"

echo.
echo All services are starting...
echo Frontend URL: http://localhost:3000
echo API Documentation URL: http://localhost:8000/docs
echo.
pause