#!/bin/bash

echo "============================================"
echo "   FAANG Resume Analyzer - Quick Start"
echo "============================================"
echo

echo "[1/3] Starting Backend Server..."
cd backend
source venv/bin/activate
uvicorn main:app --reload --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!

echo "[2/3] Starting Frontend Server..."
cd ..
npm run dev &
FRONTEND_PID=$!

echo "[3/3] Opening Browser..."
sleep 5
if command -v open &> /dev/null; then
    open http://localhost:3000
elif command -v xdg-open &> /dev/null; then
    xdg-open http://localhost:3000
else
    echo "Please open http://localhost:3000 in your browser"
fi

echo
echo "============================================"
echo "   🚀 FAANG Resume Analyzer is running!"
echo "   Frontend: http://localhost:3000"
echo "   Backend:  http://localhost:8000"
echo "   API Docs: http://localhost:8000/docs"
echo "============================================"
echo
echo "Press Ctrl+C to stop both servers"

# Function to handle cleanup
cleanup() {
    echo
    echo "Stopping servers..."
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    exit 0
}

# Set trap to handle SIGINT (Ctrl+C)
trap cleanup SIGINT

# Wait for processes
wait
