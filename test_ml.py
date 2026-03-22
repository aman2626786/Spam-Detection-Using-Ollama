"""
Test ML Model Loading
"""
from ml_engine import MLSpamDetector

print("=" * 60)
print("Testing ML Model")
print("=" * 60)

# Initialize detector
detector = MLSpamDetector()

if detector.model is None:
    print("\n❌ Model failed to load!")
    print("\nTroubleshooting:")
    print("1. Check if 'spam_classifier_extratrees (1).pkl' exists")
    print("2. Make sure you're in the correct directory")
    print("3. Try renaming file to 'spam_classifier.pkl'")
else:
    print("\n✅ Model loaded successfully!")
    
    # Test prediction
    test_messages = [
        "URGENT! You won $1000! Click here now!",
        "Hi, let's meet for coffee tomorrow at 3pm",
        "Your account has been suspended. Verify immediately: bit.ly/verify"
    ]
    
    print("\n" + "=" * 60)
    print("Testing Predictions")
    print("=" * 60)
    
    for i, msg in enumerate(test_messages, 1):
        print(f"\nTest {i}: {msg[:50]}...")
        result = detector.predict(msg)
        
        if result.get('error'):
            print(f"  ❌ Error: {result['message']}")
        else:
            print(f"  ✅ Verdict: {result['verdict']}")
            print(f"     Confidence: {result['confidence']:.2%}")
            print(f"     Spam Score: {result['spam_score']:.2%}")

print("\n" + "=" * 60)
print("Test Complete")
print("=" * 60)
