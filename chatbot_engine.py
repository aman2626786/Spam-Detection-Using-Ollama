"""
Interactive Chatbot Engine for Scammer Conversation
"""
import requests
from typing import Dict, List

class ScammerChatbot:
    def __init__(self, base_url: str = "http://localhost:11434", model: str = "llama3.2:3b"):
        self.base_url = base_url
        self.model = model
        self.api_endpoint = f"{base_url}/api/generate"
        self.conversation_history = []
    
    def create_chatbot_persona_prompt(self, scam_analysis: Dict, scammer_message: str) -> str:
        """Optimized short prompt for fast chatbot response"""
        scam_type = scam_analysis.get('scam_type', 'Unknown')
        
        prompt = f"""You're pretending to be a naive victim. Respond naturally to keep scammer talking.

Scammer said: "{scammer_message[:200]}"
Scam type: {scam_type}

History: {self._format_history()}

Rules:
- 1-2 sentences only
- Sound curious but confused
- Ask clarifying questions
- Never reveal you're AI
- Use casual language

Your response:"""
        
        return prompt
    
    def _format_history(self) -> str:
        """Format conversation history"""
        if not self.conversation_history:
            return "No previous conversation"
        
        history = []
        for msg in self.conversation_history[-5:]:  # Last 5 messages
            role = "You" if msg['role'] == 'bot' else "Scammer"
            history.append(f"{role}: {msg['message']}")
        
        return "\n".join(history)
    
    def generate_response(self, scammer_message: str, scam_analysis: Dict) -> Dict:
        """Generate human-like response - OPTIMIZED for speed"""
        try:
            # Add scammer message to history
            self.conversation_history.append({
                'role': 'scammer',
                'message': scammer_message
            })
            
            prompt = self.create_chatbot_persona_prompt(scam_analysis, scammer_message)
            
            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "top_p": 0.9,
                    "num_predict": 80,   # Very short
                    "num_ctx": 1024      # Smaller context
                }
            }
            
            response = requests.post(self.api_endpoint, json=payload, timeout=30)  # Short timeout
            
            if response.status_code == 200:
                result = response.json()
                bot_response = result.get('response', '').strip()
                
                # Limit response length
                if len(bot_response) > 200:
                    bot_response = bot_response[:200] + "..."
                
                # Add bot response to history
                self.conversation_history.append({
                    'role': 'bot',
                    'message': bot_response
                })
                
                # Analyze what information was extracted
                extracted_info = self._analyze_extraction(scammer_message)
                
                return {
                    'error': False,
                    'response': bot_response,
                    'extracted_info': extracted_info,
                    'conversation_count': len(self.conversation_history)
                }
            else:
                return {'error': True, 'message': f'API error: {response.status_code}'}
                
        except requests.exceptions.Timeout:
            return {'error': True, 'message': 'Chatbot timeout. Try again.'}
        except Exception as e:
            return {'error': True, 'message': str(e)}
    
    def _analyze_extraction(self, scammer_message: str) -> List[str]:
        """Analyze what information scammer revealed"""
        extracted = []
        
        # Check for phone numbers
        import re
        phones = re.findall(r'\b\d{10,}\b', scammer_message)
        if phones:
            extracted.append(f"Phone number: {phones[0]}")
        
        # Check for links
        links = re.findall(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', scammer_message)
        if links:
            extracted.append(f"Suspicious link: {links[0]}")
        
        # Check for email
        emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', scammer_message)
        if emails:
            extracted.append(f"Email: {emails[0]}")
        
        # Check for money amounts
        money = re.findall(r'[$₹€£]\s*\d+|Rs\.?\s*\d+|\d+\s*(?:dollars|rupees|euros)', scammer_message, re.IGNORECASE)
        if money:
            extracted.append(f"Money request: {money[0]}")
        
        return extracted
    
    def get_conversation_summary(self) -> Dict:
        """Get summary of conversation"""
        return {
            'total_messages': len(self.conversation_history),
            'conversation': self.conversation_history,
            'extracted_info': self._get_all_extracted_info()
        }
    
    def _get_all_extracted_info(self) -> List[str]:
        """Get all extracted information from entire conversation"""
        all_info = []
        for msg in self.conversation_history:
            if msg['role'] == 'scammer':
                info = self._analyze_extraction(msg['message'])
                all_info.extend(info)
        return list(set(all_info))  # Remove duplicates
    
    def reset_conversation(self):
        """Reset conversation history"""
        self.conversation_history = []
