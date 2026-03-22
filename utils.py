"""
Utility functions for text preprocessing and analysis
"""
import re
import json
from typing import Dict, List, Tuple

def preprocess_text(text: str) -> str:
    """Clean and normalize input text"""
    text = text.strip()
    text = re.sub(r'\s+', ' ', text)
    return text

def calculate_trust_score(confidence: str, verdict: str, suspicious_count: int) -> int:
    """
    Calculate trust score (0-100) based on analysis
    Higher score = More trustworthy
    """
    base_score = 50
    
    # Adjust based on verdict
    if verdict == "Real":
        base_score = 85
    elif verdict == "Fake":
        base_score = 40
    elif verdict == "Scam":
        base_score = 10
    
    # Adjust based on confidence
    if confidence == "High":
        modifier = 0
    elif confidence == "Medium":
        modifier = -10 if verdict != "Real" else 10
    else:  # Low
        modifier = 15 if verdict == "Real" else -5
    
    # Adjust based on suspicious indicators
    base_score -= (suspicious_count * 3)
    
    # Clamp between 0-100
    return max(0, min(100, base_score + modifier))

def extract_suspicious_patterns(text: str) -> List[str]:
    """Detect suspicious patterns in text"""
    patterns = []
    lower_text = text.lower()
    
    urgency_keywords = ['urgent', 'immediately', 'act now', 'limited time', 'expires', 'hurry']
    if any(keyword in lower_text for keyword in urgency_keywords):
        patterns.append("Urgency tactics detected")
    
    info_requests = ['password', 'otp', 'cvv', 'bank account', 'credit card', 'pin']
    if any(keyword in lower_text for keyword in info_requests):
        patterns.append("Requests sensitive information")
    
    money_keywords = ['send money', 'transfer', 'payment', 'wire', 'gift card']
    if any(keyword in lower_text for keyword in money_keywords):
        patterns.append("Money transfer request")
    
    prize_keywords = ['won', 'winner', 'lottery', 'prize', 'congratulations']
    if any(keyword in lower_text for keyword in prize_keywords):
        patterns.append("Prize/lottery claim")
    
    threat_keywords = ['suspended', 'blocked', 'legal action', 'arrest', 'terminate']
    if any(keyword in lower_text for keyword in threat_keywords):
        patterns.append("Threat or intimidation")
    
    if re.search(r'bit\.ly|tinyurl|t\.co', lower_text):
        patterns.append("Shortened/suspicious links")
    
    if re.search(r'[A-Z]{5,}|!!!+|\?\?\?+', text):
        patterns.append("Excessive caps or punctuation")
    
    return patterns

def parse_llm_response(response_text: str) -> Dict:
    """Parse LLM response into structured format"""
    try:
        lines = response_text.strip().split('\n')
        result = {
            'verdict': 'Unknown',
            'confidence': 'Low',
            'reason': [],
            'suspicious_indicators': [],
            'scam_type': None,
            'follow_up_questions': [],
            'advice': []
        }
        
        current_section = None
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # Detect sections
            if line.startswith('Verdict:'):
                verdict = line.split(':', 1)[1].strip()
                result['verdict'] = verdict.split()[0] if verdict else 'Unknown'
            elif line.startswith('Confidence:'):
                result['confidence'] = line.split(':', 1)[1].strip().split()[0]
            elif line.startswith('Reason:'):
                current_section = 'reason'
            elif line.startswith('Suspicious Indicators:'):
                current_section = 'suspicious_indicators'
            elif line.startswith('Scam Type'):
                scam_info = line.split(':', 1)[1].strip() if ':' in line else None
                result['scam_type'] = scam_info if scam_info and scam_info.lower() not in ['none', 'n/a', ''] else None
                current_section = None
            elif line.startswith('Follow-up Questions:'):
                current_section = 'follow_up_questions'
            elif line.startswith('Advice:'):
                current_section = 'advice'
            elif current_section and line.startswith(('-', '•', '*', '1.', '2.', '3.')):
                # Remove bullet points and numbering
                clean_line = re.sub(r'^[-•*\d.]\s*', '', line).strip()
                if clean_line:
                    result[current_section].append(clean_line)
        
        return result
        
    except Exception as e:
        print(f"Error parsing LLM response: {e}")
        return {
            'verdict': 'Unknown',
            'confidence': 'Low',
            'reason': ['Error parsing response'],
            'suspicious_indicators': [],
            'scam_type': None,
            'follow_up_questions': [],
            'advice': ['Please try again']
        }

def generate_user_guidance(verdict: str, scam_type: str = None) -> str:
    """Generate user guidance based on verdict"""
    if verdict == "Scam":
        return "⚠️ HIGH RISK: Do not interact with this message. Block sender and report immediately."
    elif verdict == "Fake":
        return "⚠️ CAUTION: This appears to be misinformation. Verify from official sources before sharing."
    else:
        return "✅ Seems reliable, but always cross-check important information from official sources."
