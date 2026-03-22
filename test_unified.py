"""
Quick test script to verify unified server configuration
"""
import sys

print("=" * 70)
print("🧪 Testing Unified Server Configuration")
print("=" * 70)

# Test 1: Check if required files exist
print("\n1️⃣ Checking required files...")
import os

required_files = [
    'app_unified.py',
    'home.html',
    'home.js',
    'home.css',
    'ml.html',
    'ml.js',
    'ml.css',
    'advanced.html',
    'advanced.js',
    'advanced.css',
    'ml_engine.py',
    'advanced_llm_engine.py',
    'chatbot_engine.py',
    'spam_classifier_extratrees (1).pkl'
]

missing_files = []
for file in required_files:
    if os.path.exists(file):
        print(f"   ✅ {file}")
    else:
        print(f"   ❌ {file} - MISSING!")
        missing_files.append(file)

if missing_files:
    print(f"\n❌ Missing {len(missing_files)} files!")
    sys.exit(1)

# Test 2: Check imports
print("\n2️⃣ Checking Python imports...")
try:
    from flask import Flask
    print("   ✅ Flask")
except ImportError:
    print("   ❌ Flask - NOT INSTALLED")

try:
    from flask_cors import CORS
    print("   ✅ Flask-CORS")
except ImportError:
    print("   ❌ Flask-CORS - NOT INSTALLED")

try:
    import pandas
    print("   ✅ Pandas")
except ImportError:
    print("   ❌ Pandas - NOT INSTALLED")

try:
    import sklearn
    print("   ✅ Scikit-learn")
except ImportError:
    print("   ❌ Scikit-learn - NOT INSTALLED")

# Test 3: Check ML model
print("\n3️⃣ Checking ML model...")
try:
    from ml_engine import MLSpamDetector
    detector = MLSpamDetector()
    if detector.model is not None:
        print("   ✅ ML model loaded successfully")
    else:
        print("   ❌ ML model failed to load")
except Exception as e:
    print(f"   ❌ Error loading ML model: {e}")

# Test 4: Check Ollama connection
print("\n4️⃣ Checking Ollama connection...")
try:
    import requests
    response = requests.get('http://localhost:11434/api/tags', timeout=2)
    if response.status_code == 200:
        print("   ✅ Ollama is running")
        data = response.json()
        models = [m['name'] for m in data.get('models', [])]
        if 'llama3.2:3b' in models:
            print("   ✅ LLaMA 3.2:3B model available")
        else:
            print(f"   ⚠️  Available models: {models}")
    else:
        print("   ❌ Ollama not responding")
except Exception as e:
    print(f"   ⚠️  Ollama not running (Advanced features will be disabled)")
    print(f"      Error: {e}")

# Test 5: Check home.html for basic detection references
print("\n5️⃣ Checking for removed basic detection...")
with open('home.html', 'r', encoding='utf-8') as f:
    content = f.read()
    if 'basic-page' in content:
        print("   ⚠️  Found 'basic-page' reference in home.html")
    else:
        print("   ✅ No basic-page references found")
    
    if 'index.html' in content:
        print("   ⚠️  Found 'index.html' reference in home.html")
    else:
        print("   ✅ No index.html references found")

# Test 6: Check home.js keyboard shortcuts
print("\n6️⃣ Checking keyboard shortcuts...")
with open('home.js', 'r', encoding='utf-8') as f:
    content = f.read()
    if "Alt+2 (Basic)" in content:
        print("   ❌ Old keyboard shortcut found")
    elif "Alt+2 (ML)" in content:
        print("   ✅ Keyboard shortcuts updated correctly")
    else:
        print("   ⚠️  Could not verify keyboard shortcuts")

print("\n" + "=" * 70)
print("✅ Configuration test complete!")
print("=" * 70)
print("\n🚀 To start the server, run:")
print("   python app_unified.py")
print("\n   or")
print("\n   start.bat")
print("=" * 70)
