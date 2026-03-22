"""
Unified Flask API - ML + Advanced Systems Only
"""
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import logging

# Import ML and Advanced engines only
try:
    from ml_engine import MLSpamDetector
    ml_available = True
except Exception as e:
    print(f"ML Engine not available: {e}")
    ml_available = False

try:
    from advanced_llm_engine import AdvancedLLMEngine
    from chatbot_engine import ScammerChatbot
    advanced_available = True
except Exception as e:
    print(f"Advanced Engine not available: {e}")
    advanced_available = False

app = Flask(__name__, static_folder='.')
CORS(app)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize engines
if ml_available:
    ml_detector = MLSpamDetector()
if advanced_available:
    advanced_llm = AdvancedLLMEngine(model="llama3.2:3b")
    sessions = {}
    chatbots = {}

# Serve static files
@app.route('/')
def serve_home():
    """Serve home page"""
    return send_from_directory('.', 'home.html')

@app.route('/<path:path>')
def serve_static(path):
    """Serve static files"""
    return send_from_directory('.', path)

@app.route('/health', methods=['GET'])
def health_check():
    """Check all systems"""
    status = {
        'status': 'running',
        'systems': {
            'ml': ml_available and (ml_detector.model is not None if ml_available else False),
            'advanced': advanced_available and (advanced_llm.check_connection() if advanced_available else False)
        }
    }
    
    if advanced_available:
        status['ollama_connected'] = advanced_llm.check_connection()
        status['current_model'] = advanced_llm.model
    
    return jsonify(status)

# ============ ML DETECTION ============
@app.route('/analyze-ml', methods=['POST'])
def analyze_ml():
    """ML detection endpoint"""
    if not ml_available:
        return jsonify({'error': True, 'message': 'ML model not available'}), 503
    
    try:
        data = request.get_json()
        if not data or 'text' not in data:
            return jsonify({'error': True, 'message': 'Missing "text" field'}), 400
        
        text = data['text'].strip()
        if len(text) < 5:
            return jsonify({'error': True, 'message': 'Text too short'}), 400
        
        result = ml_detector.predict(text)
        
        if result.get('error'):
            return jsonify(result), 503
        
        response = {
            'success': True,
            'verdict': result['verdict'],
            'is_spam': result['is_spam'],
            'confidence': result['confidence'],
            'confidence_level': result['confidence_level'],
            'risk_level': result['risk_level'],
            'spam_score': result['spam_score'],
            'features': result['features'],
            'indicators': result['analysis']['indicators'],
            'recommendations': result['analysis']['recommendations']
        }
        
        return jsonify(response), 200
        
    except Exception as e:
        return jsonify({'error': True, 'message': str(e)}), 500

# ============ ADVANCED DETECTION ============
@app.route('/analyze-advanced', methods=['POST'])
def analyze_advanced():
    """Advanced detection endpoint"""
    if not advanced_available:
        return jsonify({'error': True, 'message': 'Advanced system not available'}), 503
    
    try:
        data = request.get_json()
        if not data or 'text' not in data:
            return jsonify({'error': True, 'message': 'Missing "text" field'}), 400
        
        message = data['text'].strip()
        if len(message) < 10:
            return jsonify({'error': True, 'message': 'Message too short'}), 400
        
        analysis = advanced_llm.analyze_message(message)
        
        if analysis.get('error'):
            return jsonify(analysis), 503
        
        import uuid
        session_id = str(uuid.uuid4())
        sessions[session_id] = {'original_message': message, 'analysis': analysis, 'conversation': []}
        
        response = {
            'success': True,
            'session_id': session_id,
            'verdict': analysis.get('verdict'),
            'confidence': analysis.get('confidence'),
            'risk_level': analysis.get('risk_level'),
            'scam_type': analysis.get('scam_type'),
            'reasoning_chain': analysis.get('reasoning_chain', []),
            'suspicious_indicators': analysis.get('suspicious_indicators', []),
            'scammer_goal': analysis.get('scammer_goal'),
            'raw_analysis': analysis.get('raw_response', '')
        }
        
        return jsonify(response), 200
        
    except Exception as e:
        return jsonify({'error': True, 'message': str(e)}), 500

# ============ CHATBOT ============
@app.route('/chat', methods=['POST'])
def chat():
    """Chatbot endpoint"""
    if not advanced_available:
        return jsonify({'error': True, 'message': 'Chatbot not available'}), 503
    
    try:
        data = request.get_json()
        if not data or 'session_id' not in data or 'scammer_message' not in data:
            return jsonify({'error': True, 'message': 'Missing fields'}), 400
        
        session_id = data['session_id']
        scammer_message = data['scammer_message'].strip()
        
        if session_id not in sessions:
            return jsonify({'error': True, 'message': 'Invalid session'}), 404
        
        if session_id not in chatbots:
            chatbots[session_id] = ScammerChatbot()
        
        result = chatbots[session_id].generate_response(scammer_message, sessions[session_id]['analysis'])
        
        if result.get('error'):
            return jsonify(result), 503
        
        return jsonify({
            'success': True,
            'bot_response': result['response'],
            'extracted_info': result['extracted_info'],
            'conversation_count': result['conversation_count']
        }), 200
        
    except Exception as e:
        return jsonify({'error': True, 'message': str(e)}), 500

@app.route('/api', methods=['GET'])
def api_info():
    """API information"""
    return jsonify({
        'name': 'Unified Scam Detection API',
        'version': '3.0.0',
        'systems': {
            'ml': ml_available,
            'advanced': advanced_available
        },
        'endpoints': {
            '/': 'Home page',
            '/health': 'System status',
            '/analyze-ml': 'ML detection (Fast)',
            '/analyze-advanced': 'Advanced detection (Deep)',
            '/chat': 'Interactive chatbot'
        }
    })

if __name__ == '__main__':
    print("=" * 70)
    print("🛡️  UNIFIED SCAM DETECTION PLATFORM")
    print("=" * 70)
    print(f"✅ ML System: {'Available' if ml_available else 'Not Available'}")
    print(f"✅ Advanced System: {'Available' if advanced_available else 'Not Available'}")
    
    if advanced_available and advanced_llm.check_connection():
        print("✅ Ollama connected")
    
    print("=" * 70)
    print("🚀 Starting unified server on http://localhost:8000")
    print("=" * 70)
    print("\nAccess:")
    print("  http://localhost:8000           → Home Page")
    print("  http://localhost:8000/ml.html    → ML Detection (Fast)")
    print("  http://localhost:8000/advanced.html → Advanced System (Deep)")
    print("=" * 70)
    
    app.run(debug=True, host='0.0.0.0', port=8000)
