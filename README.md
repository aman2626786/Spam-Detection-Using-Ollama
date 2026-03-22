# 🛡️ AI-Powered Scam Detection Assistant

An intelligent web-based platform that uses **LLaMA 3.2:3B via Ollama** to analyze suspicious messages and detect scams, fake news, and phishing attempts.

## 🌟 Features

- **AI-Powered Analysis**: Uses LLaMA 3.2:3B for intelligent content understanding
- **Real-time Classification**: Categorizes messages as Real, Fake, or Scam
- **Trust Score (0-100)**: Quantitative trustworthiness metric
- **Confidence Levels**: High/Medium/Low confidence ratings
- **Scam Type Detection**: Identifies phishing, lottery scams, financial fraud, OTP fraud, etc.
- **Suspicious Pattern Detection**: Combines rule-based + AI analysis
- **Interactive Follow-ups**: AI-generated contextual questions
- **Safety Guidance**: Actionable recommendations based on threat level
- **Modern UI**: Clean, responsive design with smooth animations

## 🏗️ Architecture

```
Frontend (HTML/CSS/JS) → Flask API → LLM Engine → Ollama → LLaMA 3.2:3B
```

### Components

- **Frontend**: Modern web interface with real-time updates
- **Flask API** (`app.py`): RESTful backend with CORS support
- **LLM Engine** (`llm_engine.py`): Ollama integration and prompt engineering
- **Utils** (`utils.py`): Text preprocessing, pattern detection, scoring

## 🚀 Quick Start

### 1. Install Ollama

**Windows**: Download from https://ollama.ai/download

**Linux/Mac**:
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

### 2. Pull the Model

```bash
ollama pull llama3.2:3b
```

### 3. Start Ollama

```bash
ollama serve
```

### 4. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 5. Start Backend

```bash
python app.py
```

Backend runs on: `http://localhost:5000`

### 6. Open Frontend

Open `index.html` in your browser.

## 📡 API Endpoints

### `GET /health`
Check API and Ollama status

### `POST /analyze`
Analyze message for scams/fake news

**Request:**
```json
{
  "text": "Your message here"
}
```

**Response:**
```json
{
  "success": true,
  "final_prediction": "Scam",
  "confidence": "High",
  "trust_score": 15,
  "llm_result": {
    "verdict": "Scam",
    "reason": ["..."],
    "suspicious_indicators": ["..."],
    "scam_type": "Phishing Scam"
  },
  "follow_up_questions": ["..."],
  "advice": ["..."],
  "user_guidance": "..."
}
```

### `GET /models`
List available Ollama models

## 🧪 Testing

Run the test script:
```bash
python test_api.py
```

## 🔍 Detection Capabilities

The system analyzes:
- Urgency and pressure tactics
- Personal/financial information requests
- Prize and lottery claims
- Threats and intimidation
- Suspicious links (shortened URLs)
- Money transfer requests
- Poor grammar and formatting
- Organization impersonation
- Phishing attempts
- OTP fraud patterns

## 💡 Offline Capability

**Backend**: ✅ Completely offline (Ollama runs locally)
**Frontend**: ✅ No internet required
**Model**: ✅ Runs on your machine (no cloud API)

**System Requirements:**
- RAM: 4GB minimum (8GB recommended)
- Storage: ~2GB for model
- CPU: Modern multi-core processor

## 🛠️ Troubleshooting

**"Ollama is not running"**
- Start Ollama: `ollama serve`
- Check port 11434 is free

**"Model not found"**
- Pull model: `ollama pull llama3.2:3b`
- Verify: `ollama list`

**Slow responses**
- First request loads model (10-30s)
- Subsequent requests: 2-5s
- Consider using GPU acceleration

## 📝 Example Usage

```python
import requests

response = requests.post('http://localhost:5000/analyze', json={
    'text': 'URGENT! Click here to claim your prize!'
})

print(response.json())
```

## ⚠️ Disclaimer

This tool provides AI-assisted guidance. Always verify suspicious messages with official sources and report scams to appropriate authorities.

## 📄 License

Open source - use freely for educational and commercial purposes.
