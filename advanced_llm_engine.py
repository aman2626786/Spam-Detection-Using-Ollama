"""
Advanced LLM Engine with Multi-Step Reasoning and Interactive Scammer Trap
"""
import requests
import json
from typing import Dict, List, Optional

class AdvancedLLMEngine:
    def __init__(self, base_url: str = "http://localhost:11434", model: str = "llama3.2:3b"):
        self.base_url = base_url
        self.model = model
        self.api_endpoint = f"{base_url}/api/generate"
        self.conversation_history = []
    
    def check_connection(self) -> bool:
        """Check if Ollama is running"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            return response.status_code == 200
        except:
            return False
    
    def create_initial_analysis_prompt(self, message: str) -> str:
        """Optimized short prompt for faster response"""
        prompt = f"""Analyze this message quickly:

"{message[:400]}"

Provide:
Verdict: Real/Fake/Scam
Confidence: High/Medium/Low
Risk Level: Critical/High/Medium/Low
Scam Type: [type or None]
Reasoning Chain:
1. [observation]
2. [pattern]
3. [conclusion]
Scammer's Goal: [if scam]

Be concise."""
        
        return prompt
    
    def create_interaction_prompt(self, original_message: str, analysis: Dict, user_context: str = "") -> str:
        """Optimized prompt for trap questions"""
        prompt = f"""Generate 3 trap questions for this scam:

Message: "{original_message[:300]}"
Type: {analysis.get('scam_type', 'Unknown')}

Format:
Question 1: [question]
Purpose: [why]

Question 2: [question]
Purpose: [why]

Question 3: [question]
Purpose: [why]

Red Flags: [2-3 flags]
Tips: [2 safety tips]

Be brief."""
        
        return prompt
    
    def create_deep_analysis_prompt(self, message: str, conversation_data: List[Dict]) -> str:
        """Step 3: Deep dive analysis after interaction"""
        conversation_text = "\n".join([f"Q: {item['question']}\nA: {item['answer']}" for item in conversation_data])
        
        prompt = f"""You are conducting a DEEP FORENSIC ANALYSIS of a scam operation.

ORIGINAL MESSAGE:
\"\"\"{message}\"\"\"

CONVERSATION HISTORY:
{conversation_text}

DEEP ANALYSIS TASKS:

1. SCAMMER PROFILE
- Sophistication level (amateur/professional/organized crime)
- Likely location/origin
- Target demographic
- Operation scale (individual/small group/large operation)

2. MODUS OPERANDI
- Step-by-step breakdown of their scam process
- Psychological manipulation techniques used
- Technical methods employed
- Success indicators they look for

3. EVIDENCE COLLECTION
- Key pieces of evidence gathered
- Inconsistencies in their story
- Technical traces (phone numbers, links, patterns)
- Connection to known scam networks

4. TRAP EFFECTIVENESS
- How well did our questions expose them?
- What did they reveal unintentionally?
- Where did they make mistakes?
- What can be reported to authorities?

5. VICTIM PROTECTION
- How to protect others from this scam
- Warning signs to share
- Reporting procedures
- Prevention strategies

6. FINAL ASSESSMENT
- Overall threat level
- Likelihood of success if victim complies
- Potential financial/personal damage
- Recommended actions

Provide comprehensive analysis in structured format:

Scammer Profile:
[Detailed profile]

Operation Analysis:
[How the scam works]

Evidence Gathered:
- [Evidence 1]
- [Evidence 2]
- [Evidence 3]

Trap Results:
[What we learned from interaction]

Protection Strategy:
[How to protect and report]

Final Recommendations:
[Actionable steps]

Provide your deep analysis now."""
        
        return prompt
    
    def analyze_message(self, message: str) -> Dict:
        """Initial message analysis with reasoning - OPTIMIZED"""
        if not self.check_connection():
            return {'error': True, 'message': 'Ollama not running. Please start: ollama serve'}
        
        prompt = self.create_initial_analysis_prompt(message)
        
        try:
            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.3,
                    "top_p": 0.9,
                    "num_predict": 400,  # Reduced from 1000
                    "num_ctx": 2048      # Smaller context
                }
            }
            
            print(f"[INFO] Sending optimized request to Ollama...")
            response = requests.post(self.api_endpoint, json=payload, timeout=60)  # Reduced from 180
            
            if response.status_code == 200:
                result = response.json()
                llm_output = result.get('response', '')
                
                parsed = self.parse_analysis_response(llm_output)
                parsed['raw_response'] = llm_output
                parsed['error'] = False
                
                return parsed
            else:
                return {'error': True, 'message': f'API error: {response.status_code}'}
                
        except requests.exceptions.Timeout:
            return {'error': True, 'message': 'Timeout. Use ML Detection for faster results.'}
        except requests.exceptions.ConnectionError:
            return {'error': True, 'message': 'Cannot connect to Ollama. Make sure "ollama serve" is running.'}
        except Exception as e:
            return {'error': True, 'message': f'Error: {str(e)}'}
    
    def generate_trap_questions(self, message: str, analysis: Dict, user_context: str = "") -> Dict:
        """Generate intelligent questions - OPTIMIZED"""
        if not self.check_connection():
            return {'error': True, 'message': 'Ollama not running'}
        
        prompt = self.create_interaction_prompt(message, analysis, user_context)
        
        try:
            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.5,
                    "top_p": 0.9,
                    "num_predict": 300,  # Reduced from 800
                    "num_ctx": 2048
                }
            }
            
            print(f"[INFO] Generating trap questions...")
            response = requests.post(self.api_endpoint, json=payload, timeout=45)  # Reduced from 180
            
            if response.status_code == 200:
                result = response.json()
                llm_output = result.get('response', '')
                
                parsed = self.parse_interaction_response(llm_output)
                parsed['raw_response'] = llm_output
                parsed['error'] = False
                
                return parsed
            else:
                return {'error': True, 'message': f'API error: {response.status_code}'}
                
        except requests.exceptions.Timeout:
            return {'error': True, 'message': 'Timeout. Try again.'}
        except Exception as e:
            return {'error': True, 'message': f'Error: {str(e)}'}
    
    def deep_analysis(self, message: str, conversation_data: List[Dict]) -> Dict:
        """Perform deep forensic analysis"""
        if not self.check_connection():
            return {'error': True, 'message': 'Ollama not running'}
        
        prompt = self.create_deep_analysis_prompt(message, conversation_data)
        
        try:
            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.3,
                    "top_p": 0.9,
                    "num_predict": 1500
                }
            }
            
            response = requests.post(self.api_endpoint, json=payload, timeout=180)
            
            if response.status_code == 200:
                result = response.json()
                llm_output = result.get('response', '')
                
                return {
                    'error': False,
                    'analysis': llm_output,
                    'raw_response': llm_output
                }
            else:
                return {'error': True, 'message': f'API error: {response.status_code}'}
                
        except Exception as e:
            return {'error': True, 'message': str(e)}
    
    def parse_analysis_response(self, response: str) -> Dict:
        """Parse initial analysis response"""
        result = {
            'verdict': 'Unknown',
            'confidence': 'Low',
            'risk_level': 'Low',
            'scam_type': None,
            'reasoning_chain': [],
            'suspicious_indicators': [],
            'scammer_goal': None,
            'manipulation_tactics': [],
            'trap_strategy': None
        }
        
        lines = response.strip().split('\n')
        current_section = None
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            if 'Verdict:' in line:
                result['verdict'] = line.split(':', 1)[1].strip().split()[0]
            elif 'Confidence:' in line:
                result['confidence'] = line.split(':', 1)[1].strip().split()[0]
            elif 'Risk Level:' in line:
                result['risk_level'] = line.split(':', 1)[1].strip().split()[0]
            elif 'Scam Type:' in line:
                scam = line.split(':', 1)[1].strip()
                result['scam_type'] = scam if scam.lower() not in ['none', 'n/a'] else None
            elif 'Scammer\'s Goal:' in line or 'Scammer Goal:' in line:
                result['scammer_goal'] = line.split(':', 1)[1].strip()
            elif 'Trap Strategy:' in line:
                result['trap_strategy'] = line.split(':', 1)[1].strip()
            elif 'Reasoning Chain:' in line:
                current_section = 'reasoning_chain'
            elif 'Suspicious Indicators:' in line:
                current_section = 'suspicious_indicators'
            elif 'Manipulation Tactics:' in line:
                current_section = 'manipulation_tactics'
            elif current_section and line.startswith(('-', '•', '*', '1.', '2.', '3.', '4.', '5.', '6.', '7.')):
                clean_line = line.lstrip('-•*0123456789. ').strip()
                if clean_line:
                    result[current_section].append(clean_line)
        
        return result
    
    def parse_interaction_response(self, response: str) -> Dict:
        """Parse trap questions response"""
        result = {
            'questions': [],
            'expected_responses': [],
            'red_flags': [],
            'safe_engagement_tips': []
        }
        
        lines = response.strip().split('\n')
        current_question = None
        current_section = None
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            if line.startswith('Question'):
                if ':' in line:
                    question_text = line.split(':', 1)[1].strip()
                    current_question = {'question': question_text, 'purpose': ''}
                    result['questions'].append(current_question)
            elif line.startswith('Purpose:') and current_question:
                current_question['purpose'] = line.split(':', 1)[1].strip()
            elif 'Expected Scammer Responses:' in line:
                current_section = 'expected_responses'
            elif 'Red Flags to Watch:' in line:
                current_section = 'red_flags'
            elif 'Safe Engagement Tips:' in line:
                current_section = 'safe_engagement_tips'
            elif current_section and line.startswith(('-', '•', '*')):
                clean_line = line.lstrip('-•* ').strip()
                if clean_line:
                    result[current_section].append(clean_line)
        
        return result
