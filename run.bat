@echo off
echo ========================================
echo   Scam Detection API - Starting...
echo ========================================
echo.

echo Checking Ollama connection...
curl -s http://localhost:11434/api/tags >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Ollama is not running!
    echo.
    echo Please start Ollama first:
    echo   1. Open a new terminal
    echo   2. Run: ollama serve
    echo.
    pause
    exit /b 1
)

echo [OK] Ollama is running
echo.

echo Starting Flask API...
python app.py

pause
