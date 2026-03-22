# 🚀 Setup Guide

## Prerequisites

1. **Python 3.8+** installed
2. **Ollama** installed and running

## Step 1: Install Ollama

### Windows
Download from: https://ollama.ai/download

### Linux/Mac
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

## Step 2: Pull the Model

```bash
ollama pull llama3.2:3b
```

## Step 3: Start Ollama Service

```bash
ollama serve
```

Keep this terminal running in the background.

## Step 4: Install Python Dependencies

```bash
pip install -r requirements.txt
```

## Step 5: Start the Backend

```bash
python app.py
```

The API will start on `http://localhost:5000`

## Step 6: Open the Frontend

Simply open `index.html` in your web browser.

## Testing the Setup

1. Check backend health:
   ```bash
   curl http://localhost:5000/health
   ```

2. Test analysis:
   ```bash
   curl -X POST http://localhost:5000/analyze \
     -H "Content-Type: application/json" \
     -d '{"text": "URGENT! Your account will be suspended. Click here immediately!"}'
   ```

## Troubleshooting

### "Ollama is not running"
- Make sure `ollama serve` is running
- Check if port 11434 is accessible

### "Model not found"
- Run: `ollama pull llama3.2:3b`
- Verify with: `ollama list`

### CORS errors in browser
- Make sure Flask-CORS is installed
- Backend must be running on port 5000

## Architecture

```
Frontend (HTML/CSS/JS)
    ↓
Flask API (app.py)
    ↓
LLM Engine (llm_engine.py)
    ↓
Ollama API (localhost:11434)
    ↓
LLaMA 3.2:3B Model
```

## API Endpoints

- `GET /` - API information
- `GET /health` - Health check
- `GET /models` - List available models
- `POST /analyze` - Analyze message

## Performance Notes

- First request may take 10-30 seconds (model loading)
- Subsequent requests: 2-5 seconds
- Model uses ~2GB RAM
