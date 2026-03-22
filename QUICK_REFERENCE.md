# 🚀 Quick Reference Guide

## Start Server

```bash
start.bat
```

## Access Application

```
http://localhost:8000
```

## Available Features

| Feature | URL | Speed | Requires Ollama |
|---------|-----|-------|-----------------|
| Home Page | http://localhost:8000 | - | No |
| ML Detection | http://localhost:8000/ml.html | < 1s | No |
| Advanced System | http://localhost:8000/advanced.html | 5-10s | Yes |

## Keyboard Shortcuts

- `Alt + 1` → Home
- `Alt + 2` → ML Detection
- `Alt + 3` → Advanced System

## What Changed

✅ Removed: Basic Detection feature
✅ Added: Unified server on port 8000
✅ Updated: Navigation and keyboard shortcuts
✅ Kept: ML Detection + Advanced System

## Troubleshooting

### ML Not Working
- Check if `spam_classifier_extratrees (1).pkl` exists
- Run: `python test_unified.py`

### Advanced System Not Working
- Check if Ollama is running: `curl http://localhost:11434/api/tags`
- Start Ollama if needed
- Verify LLaMA 3.2:3B is installed

### Port Already in Use
- Stop any other servers on port 8000
- Or change port in `app_unified.py`

## Files Modified

1. `home.html` - Removed basic detection page
2. `home.js` - Updated keyboard shortcuts
3. `home.css` - Removed unused basic button styles
4. `app_unified.py` - Already configured for unified server
5. `start.bat` - Already configured to start unified server

## Test Everything

```bash
python test_unified.py
```

This will verify:
- All files present
- Python packages installed
- ML model loads
- Ollama connection
- Basic detection removed
- Keyboard shortcuts correct

## Done! 🎉

Your unified scam detection platform is ready to use!
