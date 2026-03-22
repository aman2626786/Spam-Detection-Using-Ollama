# 🛡️ AI-Powered Scam Detection Assistant (हिंदी गाइड)

**LLaMA 3.2:3B via Ollama** का उपयोग करके बनाया गया एक intelligent platform जो fake news, scams, और phishing को detect करता है।

## ✨ मुख्य Features

- **AI-Powered Analysis**: LLaMA 3.2:3B से intelligent content समझ
- **Real-time Classification**: Real, Fake, या Scam में categorize करता है
- **Trust Score (0-100)**: विश्वसनीयता का numerical metric
- **Confidence Levels**: High/Medium/Low confidence ratings
- **Scam Type Detection**: Phishing, lottery scams, financial fraud, etc.
- **Interactive Follow-ups**: AI-generated contextual questions
- **Modern UI**: सुंदर, responsive design
- **100% Offline**: पूरी तरह से offline काम करता है

## 🚀 Setup (5 मिनट में)

### Step 1: Ollama Install करें

**Windows:**
```
https://ollama.ai/download से download करें
```

**Linux/Mac:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

### Step 2: Model Download करें

```bash
ollama pull llama3.2:3b
```

यह ~2GB download होगा।

### Step 3: Ollama Start करें

एक terminal खोलें और चलाएं:
```bash
ollama serve
```

इस terminal को खुला रखें!

### Step 4: Python Packages Install करें

```bash
pip install -r requirements.txt
```

### Step 5: Backend Start करें

**Windows:**
```bash
run.bat
```

**Linux/Mac:**
```bash
chmod +x run.sh
./run.sh
```

या manually:
```bash
python app.py
```

### Step 6: Frontend खोलें

`index.html` को अपने browser में खोलें। बस हो गया! 🎉

## 💡 कैसे Use करें

1. Browser में `index.html` खोलें
2. Suspicious message को text area में paste करें
3. "Analyze Message" button पर click करें
4. Results देखें और safety advice follow करें

## 🔍 क्या Detect करता है?

- **Urgency Tactics**: "तुरंत करें", "अभी", "समय सीमित"
- **Personal Info Requests**: Password, OTP, bank details
- **Prize Claims**: "आपने जीता", "lottery", "इनाम"
- **Threats**: "account suspend", "legal action", "गिरफ्तारी"
- **Suspicious Links**: bit.ly, tinyurl जैसे shortened URLs
- **Money Requests**: "पैसे भेजें", "transfer करें"
- **Impersonation**: Bank, government, companies की नकल

## 📊 Output Format

```json
{
  "final_prediction": "Scam",           // Real/Fake/Scam
  "confidence": "High",                 // High/Medium/Low
  "trust_score": 15,                    // 0-100 (higher = better)
  "scam_type": "Phishing Scam",        // Scam का type
  "suspicious_indicators": [...],       // Red flags
  "follow_up_questions": [...],         // User से questions
  "advice": [...],                      // Safety advice
  "user_guidance": "..."                // Quick guidance
}
```

## 🧪 Testing

Test script चलाएं:
```bash
python test_api.py
```

## 📱 Example Messages to Test

### Test 1: Scam (Expected: Scam - High)
```
URGENT! आपका bank account suspend हो गया है। 
तुरंत इस link पर click करें और password दें: bit.ly/verify123
24 घंटे में action नहीं लिया तो legal action होगा!
```

### Test 2: Real (Expected: Real - High)
```
नमस्ते, कल की meeting का reminder है जो 3 बजे है।
कृपया अपनी project updates लेकर आएं। धन्यवाद!
```

### Test 3: Fake (Expected: Fake - Medium/High)
```
वैज्ञानिकों ने खोजा: रोज़ 10 गिलास पानी पीने से सभी बीमारियां ठीक!
इस amazing news को सबके साथ share करें!
```

## 🎯 API Endpoints

### Health Check
```bash
curl http://localhost:5000/health
```

### Analyze Message
```bash
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": "आपका message यहाँ"}'
```

### List Models
```bash
curl http://localhost:5000/models
```

## ⚙️ System Requirements

- **RAM**: 4GB minimum (8GB recommended)
- **Storage**: 2GB (model के लिए)
- **OS**: Windows, Linux, या macOS
- **Python**: 3.8 या higher

## 🔧 Troubleshooting

### "Ollama is not running"
**Solution:** `ollama serve` चलाएं एक अलग terminal में

### "Model not found"
**Solution:** `ollama pull llama3.2:3b` चलाएं

### Slow response
**Normal**: पहली request में model load होता है (10-30 seconds)

### Connection refused
**Solution**: Backend port 5000 पर running होना चाहिए

## 🏗️ Architecture

```
Frontend (HTML/CSS/JS)
    ↓
Flask API (Python)
    ↓
LLM Engine
    ↓
Ollama (localhost:11434)
    ↓
LLaMA 3.2:3B Model
```

## 📁 Files Overview

### Backend Files
- `app.py` - Main Flask server
- `llm_engine.py` - Ollama integration
- `utils.py` - Helper functions
- `requirements.txt` - Dependencies

### Frontend Files
- `index.html` - UI structure
- `styles.css` - Styling
- `script.js` - Logic

### Documentation
- `README.md` - English documentation
- `README_HINDI.md` - यह file
- `SETUP.md` - Detailed setup
- `QUICK_START.md` - Quick guide
- `FEATURES.md` - Feature list

## 🌟 Key Highlights

✅ **Completely Offline**: Internet की ज़रूरत नहीं
✅ **AI-Powered**: LLaMA 3.2:3B model use करता है
✅ **Privacy-First**: कोई data cloud पर नहीं जाता
✅ **Fast**: 2-5 seconds में result
✅ **Accurate**: Hybrid analysis (rules + AI)
✅ **Beautiful UI**: Modern, responsive design
✅ **Easy Setup**: 5 minutes में ready
✅ **Production-Ready**: Clean, modular code

## 🎓 क्या सीख सकते हैं

- Flask API development
- LLM integration
- Frontend-backend connection
- REST API design
- Prompt engineering
- Response parsing
- UI/UX design

## 🔐 Privacy & Security

- ✅ सभी processing local machine पर
- ✅ कोई data store नहीं होता
- ✅ कोई cloud API नहीं
- ✅ Open source code
- ✅ No tracking

## 📞 Support

Issues या questions के लिए:
1. Documentation files पढ़ें
2. `test_api.py` चलाकर test करें
3. `/health` endpoint check करें
4. Ollama logs देखें

## ⚠️ Disclaimer

यह tool AI-assisted guidance provide करता है। हमेशा suspicious messages को official sources से verify करें और scams को appropriate authorities को report करें।

## 🎉 Ready to Use!

सभी files तैयार हैं। बस setup steps follow करें और use करना शुरू करें!

**Happy Scam Hunting! 🛡️**
