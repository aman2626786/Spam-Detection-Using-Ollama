# 📁 Project Structure

```
scam-detection/
│
├── Backend (Python + Flask)
│   ├── app.py                 # Main Flask API server
│   ├── llm_engine.py          # Ollama/LLaMA integration
│   ├── utils.py               # Helper functions & preprocessing
│   └── requirements.txt       # Python dependencies
│
├── Frontend (Web Interface)
│   ├── index.html             # Main HTML structure
│   ├── styles.css             # Modern UI styling
│   └── script.js              # Frontend logic + API calls
│
├── Documentation
│   ├── README.md              # Main documentation
│   ├── SETUP.md               # Setup instructions
│   └── PROJECT_STRUCTURE.md   # This file
│
├── Testing & Utilities
│   ├── test_api.py            # API testing script
│   ├── run.sh                 # Linux/Mac startup script
│   └── run.bat                # Windows startup script
│
└── Configuration
    └── .env.example           # Environment variables template
```

## Component Details

### Backend Components

#### `app.py` (Main API Server)
- Flask application setup
- CORS configuration
- API endpoints:
  - `/health` - System health check
  - `/analyze` - Message analysis
  - `/models` - List available models
- Request validation
- Error handling
- Logging

#### `llm_engine.py` (LLM Integration)
- Ollama API client
- Connection management
- Prompt engineering
- Response parsing
- Model management
- Timeout handling

#### `utils.py` (Utilities)
- Text preprocessing
- Pattern detection (rule-based)
- Trust score calculation
- Response parsing
- User guidance generation
- Suspicious pattern extraction

### Frontend Components

#### `index.html`
- Semantic HTML structure
- Input form
- Results display sections
- Responsive layout
- Accessibility features

#### `styles.css`
- Modern gradient design
- Responsive breakpoints
- Smooth animations
- Color-coded results
- Mobile-first approach

#### `script.js`
- API communication
- Async/await patterns
- DOM manipulation
- Error handling
- Loading states
- Result visualization

## Data Flow

```
User Input (Frontend)
    ↓
JavaScript (script.js)
    ↓ HTTP POST
Flask API (app.py)
    ↓
Text Preprocessing (utils.py)
    ↓
LLM Engine (llm_engine.py)
    ↓
Ollama API (localhost:11434)
    ↓
LLaMA 3.2:3B Model
    ↓
Response Parsing (utils.py)
    ↓
Trust Score Calculation
    ↓
JSON Response
    ↓
Frontend Display
```

## Key Features by Component

### Backend Features
- ✅ RESTful API design
- ✅ Async LLM processing
- ✅ Hybrid analysis (rule-based + AI)
- ✅ Trust score algorithm
- ✅ Comprehensive error handling
- ✅ Request logging
- ✅ Model health checks

### Frontend Features
- ✅ Real-time analysis
- ✅ Loading indicators
- ✅ Animated results
- ✅ Color-coded verdicts
- ✅ Trust score visualization
- ✅ Responsive design
- ✅ Error messages

## API Request/Response Format

### Request
```json
POST /analyze
{
  "text": "Message to analyze"
}
```

### Response
```json
{
  "success": true,
  "final_prediction": "Scam",
  "confidence": "High",
  "trust_score": 15,
  "llm_result": {
    "verdict": "Scam",
    "confidence": "High",
    "reason": ["..."],
    "suspicious_indicators": ["..."],
    "scam_type": "Phishing Scam",
    "raw_response": "..."
  },
  "explanation": "...",
  "follow_up_questions": ["..."],
  "advice": ["..."],
  "user_guidance": "...",
  "scam_detection_tags": ["Phishing Scam"]
}
```

## Technology Stack

### Backend
- **Framework**: Flask 3.0.0
- **HTTP Client**: requests 2.31.0
- **CORS**: Flask-CORS 4.0.0
- **Data Processing**: pandas 2.1.4
- **LLM**: Ollama (LLaMA 3.2:3B)

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styling, flexbox, gradients
- **JavaScript ES6+**: Async/await, fetch API
- **No frameworks**: Pure vanilla JS

## Performance Characteristics

- **First Request**: 10-30 seconds (model loading)
- **Subsequent Requests**: 2-5 seconds
- **Memory Usage**: ~2GB (model)
- **CPU Usage**: Moderate during inference
- **Network**: Localhost only (no external calls)

## Security Considerations

- ✅ CORS configured for local development
- ✅ Input validation and sanitization
- ✅ No data persistence (privacy-first)
- ✅ Local processing (no cloud APIs)
- ✅ No authentication required (local use)

## Extensibility

### Easy to Add:
- Database logging (add SQLite/PostgreSQL)
- User authentication (add Flask-Login)
- Rate limiting (add Flask-Limiter)
- Caching (add Redis)
- Multiple models (modify llm_engine.py)
- Batch processing (add queue system)
- Web scraping (add URL analysis)
- Email integration (add IMAP client)

## Development vs Production

### Current Setup (Development)
- Debug mode enabled
- No authentication
- Local-only access
- Verbose logging

### Production Recommendations
- Disable debug mode
- Add authentication
- Use production WSGI server (Gunicorn)
- Add rate limiting
- Implement caching
- Add monitoring (Prometheus)
- Use reverse proxy (Nginx)
- Add SSL/TLS
