"""
Test script for the Scam Detection API
"""
import requests
import json

API_URL = "http://localhost:5000"

def test_health():
    """Test health endpoint"""
    print("\n" + "="*60)
    print("Testing /health endpoint...")
    print("="*60)
    
    response = requests.get(f"{API_URL}/health")
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))

def test_analyze(text):
    """Test analyze endpoint"""
    print("\n" + "="*60)
    print("Testing /analyze endpoint...")
    print("="*60)
    print(f"Input: {text[:100]}...")
    
    response = requests.post(
        f"{API_URL}/analyze",
        json={"text": text},
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status: {response.status_code}")
    result = response.json()
    
    if result.get('success'):
        print(f"\n✅ Verdict: {result['final_prediction']}")
        print(f"📊 Confidence: {result['confidence']}")
        print(f"🎯 Trust Score: {result['trust_score']}/100")
        print(f"\n💡 Guidance: {result['user_guidance']}")
        
        if result.get('scam_detection_tags'):
            print(f"🏷️  Tags: {', '.join(result['scam_detection_tags'])}")
        
        print(f"\n📋 Reasons:")
        for reason in result['llm_result']['reason']:
            print(f"  - {reason}")
        
        if result['llm_result']['suspicious_indicators']:
            print(f"\n⚠️  Suspicious Indicators:")
            for indicator in result['llm_result']['suspicious_indicators']:
                print(f"  - {indicator}")
        
        print(f"\n🤔 Follow-up Questions:")
        for i, q in enumerate(result['follow_up_questions'], 1):
            print(f"  {i}. {q}")
    else:
        print(f"❌ Error: {result.get('message')}")

if __name__ == "__main__":
    # Test cases
    test_cases = [
        "URGENT! Your bank account has been suspended. Click this link immediately to verify: bit.ly/verify123. Provide your password and OTP within 24 hours or face legal action!",
        
        "Hi, this is a reminder about our team meeting tomorrow at 3 PM. Please bring your project updates. Thanks!",
        
        "Congratulations! You have won $1,000,000 in the international lottery. Send $500 processing fee via Western Union to claim your prize now!"
    ]
    
    # Test health
    try:
        test_health()
    except Exception as e:
        print(f"❌ Health check failed: {e}")
        print("Make sure the Flask server is running!")
        exit(1)
    
    # Test analysis
    for i, test_text in enumerate(test_cases, 1):
        print(f"\n\n{'='*60}")
        print(f"TEST CASE {i}")
        print(f"{'='*60}")
        try:
            test_analyze(test_text)
        except Exception as e:
            print(f"❌ Test failed: {e}")
