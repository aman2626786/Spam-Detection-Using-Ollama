#!/bin/bash

echo "========================================"
echo "  Scam Detection API - Starting..."
echo "========================================"
echo ""

echo "Checking Ollama connection..."
if ! curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo "[ERROR] Ollama is not running!"
    echo ""
    echo "Please start Ollama first:"
    echo "  1. Open a new terminal"
    echo "  2. Run: ollama serve"
    echo ""
    exit 1
fi

echo "[OK] Ollama is running"
echo ""

echo "Starting Flask API..."
python3 app.py
