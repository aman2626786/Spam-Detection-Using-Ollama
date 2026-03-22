# ⚡ Quick Start Guide

## 5-Minute Setup

### Step 1: Install Ollama (2 min)

**Windows:**
```
Download and install from: https://ollama.ai/download
```

**Linux/Mac:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

### Step 2: Get the Model (1 min)

```bash
ollama pull llama3.2:3b
```

### Step 3: Start Ollama (30 sec)

Open a terminal and run:
```bash
ollama serve
```

Keep this terminal open!

### Step 4: Install Python Packages (1 min)

```bash
pip install -r requirements.txt
```

### Step 5: Start Backend (30 sec)

**Windows:**
```bash
run.bat
```

**Linux/Mac:**
```bash
chmod +x run.sh
./run.sh
```

Or manually:
```bash
python app.py
```

### Step 6: Open Frontend

Open `index.html` in your browser. Done! 🎉

## Quick Test

### Test 1: Scam Message
```
URGENT! Your bank account has been suspended. 
Click here immediately and provide your password: bit.ly/verify123
```

Expected: **Scam** (High confidence)

### Test 2: Legitimate Message
```
Hi team, reminder about our meeting tomorrow at 3 PM. 
Please bring your project updates. Thanks!
```

Expected: **Real** (High confidence)

### Test 3: Fake News
```
Scientists discover that drinking coffee cures all diseases! 
Share this amazing news with everyone!
```

Expected: **Fake** (Medium/High confidence)

## Using the API Directly

### Python
```python
import requests

response = requests.post('http://localhost:5000/analyze', 
    json={'text': 'Your message here'})
print(response.json())
```

### cURL
```bash
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": "Your message here"}'
```

### JavaScript
```javascript
fetch('http://localhost:5000/analyze', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({text: 'Your message here'})
})
.then(r => r.json())
.then(data => console.log(data));
```

## Common Issues

### "Ollama is not running"
**Solution:** Run `ollama serve` in a separate terminal

### "Model not found"
**Solution:** Run `ollama pull llama3.2:3b`

### "Connection refused"
**Solution:** Make sure backend is running on port 5000

### Slow first request
**Normal:** First request loads the model (10-30 seconds)

## What's Next?

- Read [SETUP.md](SETUP.md) for detailed setup
- Check [README.md](README.md) for full documentation
- Run `python test_api.py` for automated tests
- Explore [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) to understand the code

## System Requirements

- **RAM:** 4GB minimum (8GB recommended)
- **Storage:** 2GB for model
- **OS:** Windows, Linux, or macOS
- **Python:** 3.8 or higher

## Tips

1. Keep Ollama running in background
2. First analysis is slow (model loading)
3. Use GPU if available for faster inference
4. Check `/health` endpoint to verify setup
5. Test with `test_api.py` before using frontend

## Need Help?

1. Check if Ollama is running: `curl http://localhost:11434/api/tags`
2. Check if backend is running: `curl http://localhost:5000/health`
3. View backend logs in the terminal
4. Check browser console for frontend errors

Happy scam hunting! 🛡️
