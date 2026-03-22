"""
Advanced Flask API with Interactive Scammer Trap
"""
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from advanced_llm_engine import AdvancedLLMEngine
from chatbot_engine import ScammerChatbot
import logging
import os

app = Flask(__name__, static_folder='.')
CORS(app)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize Advanced LLM Engine
advanced_llm = AdvancedLLMEngine(model="llama3.2:3b")

# Store active sessions and chatbots
sessions = {}
chatbots = {}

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
    ollama_status = advanced_llm.check_connection()
    
    return jsonify({
        'status': 'running',
        'ollama_connected': ollama_status,
        'mode': 'Advanced Interactive Analysis',
        'current_model': advanced_llm.model
    })

@app.route('/analyze-advanced', methods=['POST'])
def analyze_advanced():
    """
    Step 1: Initial deep analysis with reasoning
    Input: { "text": "message to analyze" }
    """
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({
                'error': True,
                'message': 'Missing "text" field'
            }), 400
        
        message = data['text'].strip()
        
        if len(message) < 10:
            return jsonify({
                'error': True,
                'message': 'Message too short'
            }), 400
        
        logger.info(f"Advanced analysis started for message ({len(message)} chars)")
        
        # Perform deep analysis
        analysis = advanced_llm.analyze_message(message)
        
        if analysis.get('error'):
            return jsonify(analysis), 503
        
        # Create session ID
        import uuid
        session_id = str(uuid.uuid4())
        
        # Store session
        sessions[session_id] = {
            'original_message': message,
            'analysis': analysis,
            'conversation': []
        }
        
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
            'manipulation_tactics': analysis.get('manipulation_tactics', []),
            'trap_strategy': analysis.get('trap_strategy'),
            'raw_analysis': analysis.get('raw_response', '')
        }
        
        logger.info(f"Analysis complete: {analysis.get('verdict')} - Session: {session_id}")
        
        return jsonify(response), 200
        
    except Exception as e:
        logger.error(f"Error in analyze-advanced: {str(e)}")
        return jsonify({
            'error': True,
            'message': f'Internal error: {str(e)}'
        }), 500

@app.route('/generate-trap', methods=['POST'])
def generate_trap():
    """
    Step 2: Generate trap questions
    Input: { "session_id": "...", "user_context": "optional context" }
    """
    try:
        data = request.get_json()
        
        if not data or 'session_id' not in data:
            return jsonify({
                'error': True,
                'message': 'Missing "session_id" field'
            }), 400
        
        session_id = data['session_id']
        user_context = data.get('user_context', '')
        
        if session_id not in sessions:
            return jsonify({
                'error': True,
                'message': 'Invalid session_id'
            }), 404
        
        session = sessions[session_id]
        
        logger.info(f"Generating trap questions for session: {session_id}")
        
        # Generate trap questions
        trap_data = advanced_llm.generate_trap_questions(
            session['original_message'],
            session['analysis'],
            user_context
        )
        
        if trap_data.get('error'):
            return jsonify(trap_data), 503
        
        response = {
            'success': True,
            'session_id': session_id,
            'questions': trap_data.get('questions', []),
            'expected_responses': trap_data.get('expected_responses', []),
            'red_flags': trap_data.get('red_flags', []),
            'safe_engagement_tips': trap_data.get('safe_engagement_tips', []),
            'raw_response': trap_data.get('raw_response', '')
        }
        
        logger.info(f"Generated {len(trap_data.get('questions', []))} trap questions")
        
        return jsonify(response), 200
        
    except Exception as e:
        logger.error(f"Error in generate-trap: {str(e)}")
        return jsonify({
            'error': True,
            'message': f'Internal error: {str(e)}'
        }), 500

@app.route('/deep-analysis', methods=['POST'])
def deep_analysis():
    """
    Step 3: Deep forensic analysis after interaction
    Input: { 
        "session_id": "...", 
        "conversation": [
            {"question": "...", "answer": "..."},
            ...
        ]
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'session_id' not in data:
            return jsonify({
                'error': True,
                'message': 'Missing "session_id" field'
            }), 400
        
        session_id = data['session_id']
        conversation = data.get('conversation', [])
        
        if session_id not in sessions:
            return jsonify({
                'error': True,
                'message': 'Invalid session_id'
            }), 404
        
        session = sessions[session_id]
        session['conversation'] = conversation
        
        logger.info(f"Deep analysis for session: {session_id} with {len(conversation)} interactions")
        
        # Perform deep analysis
        deep_result = advanced_llm.deep_analysis(
            session['original_message'],
            conversation
        )
        
        if deep_result.get('error'):
            return jsonify(deep_result), 503
        
        response = {
            'success': True,
            'session_id': session_id,
            'deep_analysis': deep_result.get('analysis', ''),
            'raw_response': deep_result.get('raw_response', '')
        }
        
        logger.info(f"Deep analysis complete for session: {session_id}")
        
        return jsonify(response), 200
        
    except Exception as e:
        logger.error(f"Error in deep-analysis: {str(e)}")
        return jsonify({
            'error': True,
            'message': f'Internal error: {str(e)}'
        }), 500

@app.route('/session/<session_id>', methods=['GET'])
def get_session(session_id):
    """Get session data"""
    if session_id not in sessions:
        return jsonify({
            'error': True,
            'message': 'Session not found'
        }), 404
    
    return jsonify({
        'success': True,
        'session': sessions[session_id]
    })

@app.route('/chat', methods=['POST'])
def chat_with_scammer():
    """
    Interactive chat with scammer
    Input: { "session_id": "...", "scammer_message": "..." }
    """
    try:
        data = request.get_json()
        
        if not data or 'session_id' not in data or 'scammer_message' not in data:
            return jsonify({
                'error': True,
                'message': 'Missing required fields'
            }), 400
        
        session_id = data['session_id']
        scammer_message = data['scammer_message'].strip()
        
        if session_id not in sessions:
            return jsonify({
                'error': True,
                'message': 'Invalid session_id'
            }), 404
        
        # Create chatbot if not exists
        if session_id not in chatbots:
            chatbots[session_id] = ScammerChatbot()
        
        chatbot = chatbots[session_id]
        session = sessions[session_id]
        
        logger.info(f"Generating chatbot response for session: {session_id}")
        
        # Generate response
        result = chatbot.generate_response(scammer_message, session['analysis'])
        
        if result.get('error'):
            return jsonify(result), 503
        
        response = {
            'success': True,
            'bot_response': result['response'],
            'extracted_info': result['extracted_info'],
            'conversation_count': result['conversation_count']
        }
        
        logger.info(f"Chatbot responded: {result['response'][:50]}...")
        
        return jsonify(response), 200
        
    except Exception as e:
        logger.error(f"Error in chat: {str(e)}")
        return jsonify({
            'error': True,
            'message': f'Internal error: {str(e)}'
        }), 500

@app.route('/chat-summary/<session_id>', methods=['GET'])
def get_chat_summary(session_id):
    """Get conversation summary"""
    if session_id not in chatbots:
        return jsonify({
            'error': True,
            'message': 'No conversation found'
        }), 404
    
    chatbot = chatbots[session_id]
    summary = chatbot.get_conversation_summary()
    
    return jsonify({
        'success': True,
        'summary': summary
    })

@app.route('/api', methods=['GET'])
def index():
    """API info"""
    return jsonify({
        'name': 'Advanced Scam Detection & Trap API',
        'version': '2.0.0',
        'mode': 'Interactive Reasoning & Scammer Trap with Live Chat',
        'endpoints': {
            '/': 'GET - Home page',
            '/api': 'GET - API info',
            '/health': 'GET - Check system status',
            '/analyze-advanced': 'POST - Deep analysis with reasoning',
            '/generate-trap': 'POST - Generate trap questions',
            '/deep-analysis': 'POST - Forensic analysis after interaction',
            '/chat': 'POST - Interactive chat with scammer',
            '/chat-summary/<id>': 'GET - Get conversation summary',
            '/session/<id>': 'GET - Get session data'
        },
        'workflow': [
            '1. POST /analyze-advanced → Get initial analysis + session_id',
            '2. POST /chat → Start interactive conversation with scammer',
            '3. GET /chat-summary → Get full conversation analysis'
        ],
        'powered_by': 'Ollama (LLaMA 3.2:3B) with Advanced Reasoning & Interactive Chat'
    })

if __name__ == '__main__':
    print("=" * 70)
    print("🧠 Advanced Scam Detection & Trap System")
    print("=" * 70)
    print(f"Model: {advanced_llm.model}")
    print(f"Mode: Interactive Reasoning & Scammer Trap")
    
    if advanced_llm.check_connection():
        print("✅ Ollama connected and ready")
    else:
        print("⚠️  WARNING: Ollama not running!")
        print("   Start with: ollama serve")
    
    print("=" * 70)
    print("🚀 Starting server on http://localhost:5001")
    print("=" * 70)
    
    app.run(debug=True, host='0.0.0.0', port=5001)
