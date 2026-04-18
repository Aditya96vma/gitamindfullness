#!/bin/bash
# run.sh - GitaMind Fullstack Runner

echo "Starting GitaMind Fullstack..."

# Start Backend
cd agent-api
if [ -d ".venv" ]; then
    source .venv/bin/activate
fi
uvicorn main:app --reload --port 8000 &
BACKEND_PID=$!

# Start Frontend
cd ../web
npm run dev &
FRONTEND_PID=$!

echo "=========================================="
echo "GitaMind API Backend: http://127.0.0.1:8000"
echo "GitaMind Next.js UI: http://localhost:3000"
echo "=========================================="
echo "Press Ctrl+C to stop both servers."

trap "kill $BACKEND_PID $FRONTEND_PID; exit" SIGINT SIGTERM

wait
