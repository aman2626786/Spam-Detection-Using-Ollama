"""
ML-Based Spam Detection Engine using ExtraTrees Classifier
"""
import pickle
import re
from typing import Dict
import numpy as np

class MLSpamDetector:
    def __init__(self, model_path: str = "spam_classifier_extratrees (1).pkl"):
        self.model_path = model_path
        self.model = None
        self.vectorizer = None
        self.load_model()
    
    def load_model(self):
        """Load the trained model"""
        try:
            print(f"Loading model from: {self.model_path}")
            
            with open(self.model_path, 'rb') as f:
                data = pickle.load(f)
            
            print(f"Model data type: {type(data)}")
            
            # Check if it's a dict with model and vectorizer
            if isinstance(data, dict):
                self.model = data.get('model')
                self.vectorizer = data.get('vectorizer')
                print("Loaded model and vectorizer from dict")
            elif isinstance(data, tuple) and len(data) == 2:
                # If it's a tuple (model, vectorizer)
                self.model = data[0]
                self.vectorizer = data[1]
                print("Loaded model and vectorizer from tuple")
            else:
                # If it's just the model
                self.model = data
                self.vectorizer = None
                print("Loaded model only (no vectorizer)")
            
            print(f"✅ ML Model loaded successfully")
            print(f"   Model type: {type(self.model)}")
            print(f"   Vectorizer: {'Yes' if self.vectorizer else 'No'}")
            return True
            
        except FileNotFoundError:
            print(f"❌ Error: Model file not found at {self.model_path}")
            print(f"   Please make sure the file exists in the current directory")
            return False
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def preprocess_text(self, text: str) -> str:
        """Preprocess text for ML model"""
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters but keep spaces
        text = re.sub(r'[^a-z0-9\s]', ' ', text)
        
        # Remove extra spaces
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    def extract_features(self, text: str) -> Dict:
        """Extract additional features from text"""
        features = {}
        
        # Length features
        features['char_count'] = len(text)
        features['word_count'] = len(text.split())
        features['avg_word_length'] = features['char_count'] / max(features['word_count'], 1)
        
        # Special character counts
        features['exclamation_count'] = text.count('!')
        features['question_count'] = text.count('?')
        features['caps_count'] = sum(1 for c in text if c.isupper())
        features['digit_count'] = sum(1 for c in text if c.isdigit())
        
        # URL and link detection
        features['has_url'] = 1 if re.search(r'http[s]?://|www\.', text.lower()) else 0
        features['has_shortened_url'] = 1 if re.search(r'bit\.ly|tinyurl|t\.co', text.lower()) else 0
        
        # Spam keywords
        spam_keywords = ['urgent', 'winner', 'prize', 'click', 'free', 'offer', 'limited', 
                        'congratulations', 'claim', 'verify', 'suspended', 'account', 
                        'password', 'otp', 'bank', 'credit card']
        features['spam_keyword_count'] = sum(1 for keyword in spam_keywords if keyword in text.lower())
        
        return features
    
    def predict(self, text: str) -> Dict:
        """Predict if text is spam or not"""
        if self.model is None:
            return {
                'error': True,
                'message': 'Model not loaded'
            }
        
        try:
            # Preprocess text
            processed_text = self.preprocess_text(text)
            
            # Extract features
            text_features = self.extract_features(text)
            
            # Predict using model
            if self.vectorizer:
                # If vectorizer exists, use it
                text_vector = self.vectorizer.transform([processed_text])
                prediction = self.model.predict(text_vector)[0]
                
                # Get probability if available
                if hasattr(self.model, 'predict_proba'):
                    probabilities = self.model.predict_proba(text_vector)[0]
                    confidence = float(max(probabilities))
                else:
                    confidence = 0.85  # Default confidence
            else:
                # Direct prediction
                prediction = self.model.predict([processed_text])[0]
                confidence = 0.85
            
            # Interpret prediction
            is_spam = bool(prediction == 1 or prediction == 'spam')
            
            # Calculate detailed scores
            spam_score = self._calculate_spam_score(text_features)
            
            # Determine verdict
            if is_spam:
                if spam_score > 0.8:
                    verdict = "Scam"
                    risk_level = "High"
                elif spam_score > 0.5:
                    verdict = "Spam"
                    risk_level = "Medium"
                else:
                    verdict = "Suspicious"
                    risk_level = "Low"
            else:
                verdict = "Legitimate"
                risk_level = "Low"
            
            # Confidence level
            if confidence > 0.85:
                confidence_level = "High"
            elif confidence > 0.65:
                confidence_level = "Medium"
            else:
                confidence_level = "Low"
            
            return {
                'error': False,
                'verdict': verdict,
                'is_spam': is_spam,
                'confidence': confidence,
                'confidence_level': confidence_level,
                'risk_level': risk_level,
                'spam_score': spam_score,
                'features': text_features,
                'analysis': self._generate_analysis(text_features, is_spam, spam_score)
            }
            
        except Exception as e:
            return {
                'error': True,
                'message': f'Prediction error: {str(e)}'
            }
    
    def _calculate_spam_score(self, features: Dict) -> float:
        """Calculate spam score based on features"""
        score = 0.0
        
        # URL presence
        if features['has_url']:
            score += 0.2
        if features['has_shortened_url']:
            score += 0.3
        
        # Spam keywords
        if features['spam_keyword_count'] > 0:
            score += min(features['spam_keyword_count'] * 0.1, 0.4)
        
        # Excessive punctuation
        if features['exclamation_count'] > 2:
            score += 0.15
        
        # Excessive caps
        if features['caps_count'] > features['char_count'] * 0.3:
            score += 0.15
        
        return min(score, 1.0)
    
    def _generate_analysis(self, features: Dict, is_spam: bool, spam_score: float) -> Dict:
        """Generate detailed analysis"""
        indicators = []
        recommendations = []
        
        if is_spam:
            if features['has_url']:
                indicators.append("Contains URLs or links")
                recommendations.append("Do not click on any links")
            
            if features['has_shortened_url']:
                indicators.append("Contains shortened URLs (bit.ly, tinyurl)")
                recommendations.append("Shortened URLs can hide malicious websites")
            
            if features['spam_keyword_count'] > 0:
                indicators.append(f"Contains {features['spam_keyword_count']} spam keywords")
                recommendations.append("Be cautious of urgent or promotional language")
            
            if features['exclamation_count'] > 2:
                indicators.append("Excessive use of exclamation marks")
                recommendations.append("Legitimate messages rarely use excessive punctuation")
            
            if features['caps_count'] > features['char_count'] * 0.3:
                indicators.append("Excessive use of capital letters")
                recommendations.append("ALL CAPS is often used in spam messages")
            
            recommendations.extend([
                "Do not reply to this message",
                "Do not share personal information",
                "Report as spam",
                "Block the sender"
            ])
        else:
            indicators.append("No significant spam indicators detected")
            recommendations.extend([
                "Message appears legitimate",
                "Still verify sender if unsure",
                "Be cautious with sensitive information"
            ])
        
        return {
            'indicators': indicators,
            'recommendations': recommendations,
            'spam_score': spam_score
        }
    
    def batch_predict(self, texts: list) -> list:
        """Predict multiple texts"""
        results = []
        for text in texts:
            results.append(self.predict(text))
        return results
