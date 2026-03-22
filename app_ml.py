"""
Flask API for ML-Based Spam Detection
"""
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from ml_engine import MLSpamDetector
import logging

app = Flask(__name__, static_folder='.')
CORS(app)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize ML Detector
ml_detector = MLSpamDetector()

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
    """Check if API and ML model are ready"""
    model_loaded = ml_detector.model is not None
    
    return jsonify({
        'status': 'running',
        'ml_model_loaded': model_loaded,
        'model_type': 'ExtraTrees Classifier',
        'mode': 'ML-Based Spam Detection'
    })

@app.route('/analyze-ml', methods=['POST'])
def analyze_ml():
    """
    ML-based spam detection
    Input: { "text": "message to analyze" }
    """
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({
                'error': True,
                'message': 'Missing "text" field'
            }), 400
        
        text = data['text'].strip()
        
        if len(text) < 5:
            return jsonify({
                'error': True,
                'message': 'Text too short (minimum 5 characters)'
            }), 400
        
        logger.info(f"ML analysis for text ({len(text)} chars)")
        
        # Predict using ML model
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
        
        logger.info(f"ML prediction: {result['verdict']} (confidence: {result['confidence']:.2f})")
        
        return jsonify(response), 200
        
    except Exception as e:
        logger.error(f"Error in analyze-ml: {str(e)}")
        return jsonify({
            'error': True,
            'message': f'Internal error: {str(e)}'
        }), 500

@app.route('/batch-analyze', methods=['POST'])
def batch_analyze():
    """
    Batch analysis
    Input: { "texts": ["message1", "message2", ...] }
    """
    try:
        data = request.get_json()
        
        if not data or 'texts' not in data:
            return jsonify({
                'error': True,
                'message': 'Missing "texts" field'
            }), 400
        
        texts = data['texts']
        
        if not isinstance(texts, list):
            return jsonify({
                'error': True,
                'message': '"texts" must be an array'
            }), 400
        
        if len(texts) > 100:
            return jsonify({
                'error': True,
                'message': 'Maximum 100 texts allowed'
            }), 400
        
        logger.info(f"Batch analysis for {len(texts)} texts")
        
        results = ml_detector.batch_predict(texts)
        
        return jsonify({
            'success': True,
            'count': len(results),
            'results': results
        }), 200
        
    except Exception as e:
        logger.error(f"Error in batch-analyze: {str(e)}")
        return jsonify({
            'error': True,
            'message': f'Internal error: {str(e)}'
        }), 500

@app.route('/api', methods=['GET'])
def index():
    """API info"""
    return jsonify({
        'name': 'ML-Based Spam Detection API',
        'version': '1.0.0',
        'model': 'ExtraTrees Classifier',
        'endpoints': {
            '/': 'GET - Home page',
            '/api': 'GET - API info',
            '/health': 'GET - Check system status',
            '/analyze-ml': 'POST - ML-based spam detection',
            '/batch-analyze': 'POST - Batch analysis'
        },
        'features': [
            'Fast prediction (< 1 second)',
            'High accuracy ML model',
            'Feature extraction',
            'Spam score calculation',
            'Batch processing support'
        ]
    })

if __name__ == '__main__':
    print("=" * 70)
    print("🤖 ML-Based Spam Detection API")
    print("=" * 70)
    print(f"Model: ExtraTrees Classifier")
    
    if ml_detector.model:
        print("✅ ML Model loaded successfully")
    else:
        print("⚠️  WARNING: ML Model not loaded!")
    
    print("=" * 70)
    print("🚀 Starting server on http://localhost:5002")
    print("=" * 70)
    
    app.run(debug=True, host='0.0.0.0', port=5002)
