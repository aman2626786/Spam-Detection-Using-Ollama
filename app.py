"""
Flask API for Fake News and Scam Detection
"""
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from llm_engine import OllamaEngine
from utils import preprocess_text, calculate_trust_score, extract_suspicious_patterns, generate_user_guidance
import logging

app = Flask(__name__, static_folder='.')
CORS(app)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize Ollama engine
ollama = OllamaEngine(model="llama3.2:3b")

# Serve static files
@app.route('/')
def serve_home():
    """Serve home page"""
    return send_from_directory('.', 'home.html')

@app.route('/<path:path>')
def serve_static(path):
    """Serve static files (HTML, CSS, JS)"""
    return send_from_directory('.', path)

@app.route('/health', methods=['GET'])
def health_check():
    """Check if API and Ollama are running"""
    ollama_status = ollama.check_connection()
    available_models = ollama.get_available_models() if ollama_status else []
    
    return jsonify({
        'status': 'running',
        'ollama_connected': ollama_status,
        'available_models': available_models,
        'current_model': ollama.model
    })

@app.route('/analyze', methods=['POST'])
def analyze_message():
    """
    Main endpoint for message analysis
    Input: { "text": "message to analyze" }
    Output: Complete analysis with verdict, confidence, advice, etc.
    """
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({
                'error': True,
                'message': 'Missing "text" field in request body'
            }), 400
        
        raw_text = data['text']
        
        if not raw_text or len(raw_text.strip()) < 10:
            return jsonify({
                'error': True,
                'message': 'Text is too short. Please provide at least 10 characters.'
            }), 400
        
        # Preprocess text
        cleaned_text = preprocess_text(raw_text)
        logger.info(f"Analyzing message ({len(cleaned_text)} chars)")
        
        # Extract basic suspicious patterns (rule-based)
        rule_based_patterns = extract_suspicious_patterns(cleaned_text)
        
        # Analyze with LLM
        llm_result = ollama.analyze_with_llm(cleaned_text)
        
        if llm_result.get('error'):
            return jsonify({
                'error': True,
                'message': llm_result.get('message', 'LLM analysis failed'),
                'fallback_patterns': rule_based_patterns
            }), 503
        
        # Extract LLM analysis
        verdict = llm_result.get('verdict', 'Unknown')
        confidence = llm_result.get('confidence', 'Low')
        reason = llm_result.get('reason', [])
        suspicious_indicators = llm_result.get('suspicious_indicators', [])
        scam_type = llm_result.get('scam_type')
        follow_up_questions = llm_result.get('follow_up_questions', [])
        advice = llm_result.get('advice', [])
        
        # Combine rule-based and LLM indicators
        all_indicators = list(set(rule_based_patterns + suspicious_indicators))
        
        # Calculate trust score
        trust_score = calculate_trust_score(confidence, verdict, len(all_indicators))
        
        # Generate user guidance
        user_guidance = generate_user_guidance(verdict, scam_type)
        
        # Build response
        response = {
            'success': True,
            'final_prediction': verdict,
            'confidence': confidence,
            'trust_score': trust_score,
            'llm_result': {
                'verdict': verdict,
                'confidence': confidence,
                'reason': reason,
                'suspicious_indicators': all_indicators,
                'scam_type': scam_type,
                'raw_response': llm_result.get('raw_response', '')
            },
            'explanation': ' '.join(reason) if reason else 'Analysis completed',
            'follow_up_questions': follow_up_questions,
            'advice': advice,
            'user_guidance': user_guidance,
            'scam_detection_tags': [scam_type] if scam_type and scam_type != 'None' else []
        }
        
        logger.info(f"Analysis complete: {verdict} ({confidence} confidence, Trust: {trust_score})")
        
        return jsonify(response), 200
        
    except Exception as e:
        logger.error(f"Error in analyze endpoint: {str(e)}")
        return jsonify({
            'error': True,
            'message': f'Internal server error: {str(e)}'
        }), 500

@app.route('/models', methods=['GET'])
def list_models():
    """List available Ollama models"""
    models = ollama.get_available_models()
    
    if models is None:
        return jsonify({
            'error': True,
            'message': 'Could not connect to Ollama'
        }), 503
    
    return jsonify({
        'models': models,
        'current_model': ollama.model
    })

@app.route('/api', methods=['GET'])
def index():
    """API info endpoint"""
    return jsonify({
        'name': 'Fake News & Scam Detection API',
        'version': '1.0.0',
        'endpoints': {
            '/': 'GET - Home page',
            '/api': 'GET - API info',
            '/health': 'GET - Check API and Ollama status',
            '/analyze': 'POST - Analyze message for scams/fake news',
            '/models': 'GET - List available Ollama models'
        },
        'powered_by': 'Ollama (LLaMA 3.2:3B)'
    })

if __name__ == '__main__':
    print("=" * 60)
    print("🛡️  Fake News & Scam Detection API")
    print("=" * 60)
    print(f"Model: {ollama.model}")
    print(f"Ollama URL: {ollama.base_url}")
    
    # Check Ollama connection
    if ollama.check_connection():
        print("✅ Ollama is connected and ready")
        models = ollama.get_available_models()
        if models:
            print(f"📦 Available models: {', '.join(models)}")
    else:
        print("⚠️  WARNING: Ollama is not running!")
        print("   Start Ollama with: ollama serve")
        print("   Pull model with: ollama pull llama3.2:3b")
    
    print("=" * 60)
    print("🚀 Starting Flask server on http://localhost:5000")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
