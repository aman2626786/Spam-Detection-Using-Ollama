"""
LLM Engine for interacting with Ollama API
"""
import requests
import json
from typing import Dict, Optional, List
from utils import parse_llm_response

class OllamaEngine:
    def __init__(self, base_url: str = "http://localhost:11434", model: str = "llama3.2:3b"):
        self.base_url = base_url
        self.model = model
        self.api_endpoint = f"{base_url}/api/generate"
    
    def check_connection(self) -> bool:
        """Check if Ollama is running and accessible"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            return response.status_code == 200
        except Exception as e:
            print(f"Ollama connection error: {e}")
            return False
    
    def create_prompt(self, text: str) -> str:
        """Create optimized short prompt for faster LLM response"""
        prompt = f"""Analyze this message for scams:

"{text[:500]}"

Format:
Verdict: Real/Fake/Scam
Confidence: High/Medium/Low
Reason: [2-3 points]
Scam Type: [type or None]
Advice: [2 safety tips]

Be brief and direct."""
        
        return prompt
    
    def analyze_with_llm(self, text: str) -> Dict:
        """
        Send text to Ollama for analysis - OPTIMIZED for speed
        Returns structured analysis result
        """
        if not self.check_connection():
            return {
                'error': True,
                'message': 'Ollama is not running. Please start Ollama service.',
                'verdict': 'Unknown',
                'confidence': 'Low'
            }
        
        prompt = self.create_prompt(text)
        
        try:
            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.3,
                    "top_p": 0.9,
                    "num_predict": 300,  # Reduced for faster response
                    "num_ctx": 2048      # Smaller context window
                }
            }
            
            print(f"Sending request to Ollama ({self.model})...")
            response = requests.post(
                self.api_endpoint,
                json=payload,
                timeout=45  # Reduced timeout
            )
            
            if response.status_code == 200:
                result = response.json()
                llm_output = result.get('response', '')
                
                print(f"LLM Response received")
                
                # Parse the structured response
                parsed = parse_llm_response(llm_output)
                parsed['raw_response'] = llm_output
                parsed['error'] = False
                
                return parsed
            else:
                return {
                    'error': True,
                    'message': f'Ollama API error: {response.status_code}',
                    'verdict': 'Unknown',
                    'confidence': 'Low'
                }
                
        except requests.exceptions.Timeout:
            return {
                'error': True,
                'message': 'Ollama timeout. Try shorter message or use ML Detection instead.',
                'verdict': 'Unknown',
                'confidence': 'Low'
            }
        except requests.exceptions.ConnectionError:
            return {
                'error': True,
                'message': 'Cannot connect to Ollama. Make sure "ollama serve" is running.',
                'verdict': 'Unknown',
                'confidence': 'Low'
            }
        except Exception as e:
            return {
                'error': True,
                'message': f'Error: {str(e)}',
                'verdict': 'Unknown',
                'confidence': 'Low'
            }
    
    def get_available_models(self) -> Optional[List[str]]:
        """Get list of available models in Ollama"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            if response.status_code == 200:
                data = response.json()
                return [model['name'] for model in data.get('models', [])]
            return None
        except:
            return None
