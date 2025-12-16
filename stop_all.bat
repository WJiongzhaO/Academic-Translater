@echo off
chcp 65001 >nul
echo Stopping all Academic Translator System services...
echo.

echo Stopping all Python processes...
taskkill /f /im python.exe

echo Stopping Node.js processes...
taskkill /f /im node.exe

echo.
echo All services have been stopped.
pause