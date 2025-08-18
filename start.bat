@echo off
echo ============================================
echo    FAANG Resume Analyzer - Quick Start
echo ============================================
echo.

echo [1/3] Starting Backend Server...
cd backend
call venv\Scripts\activate.bat
start cmd /k "uvicorn main:app --reload --host 0.0.0.0 --port 8000"

echo [2/3] Starting Frontend Server...
cd ..
start cmd /k "npm run dev"

echo [3/3] Opening Browser...
timeout /t 5 /nobreak > nul
start http://localhost:3000

echo.
echo ============================================
echo    🚀 FAANG Resume Analyzer is running!
echo    Frontend: http://localhost:3000
echo    Backend:  http://localhost:8000
echo    API Docs: http://localhost:8000/docs
echo ============================================
pause
