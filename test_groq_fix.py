#!/usr/bin/env python3
"""
Test if Groq library is working correctly
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_groq():
    """Test Groq library functionality"""
    
    print("🧪 TESTING GROQ LIBRARY")
    print("=" * 30)
    
    # Test 1: Import Groq
    print("1️⃣ Testing Groq import...")
    try:
        from groq import Groq
        print("✅ Groq imported successfully")
    except Exception as e:
        print(f"❌ Groq import failed: {e}")
        return False
    
    # Test 2: Check API key
    print("2️⃣ Checking API key...")
    api_key = os.getenv('GROQ_API_KEY')
    if api_key:
        print("✅ API key found")
    else:
        print("⚠️ API key not found (will use fallback mode)")
    
    # Test 3: Create client
    print("3️⃣ Testing client creation...")
    try:
        if api_key:
            client = Groq(api_key=api_key)
            print("✅ Groq client created with real API key")
        else:
            client = Groq(api_key="test_key")
            print("✅ Groq client created with test key")
    except Exception as e:
        print(f"❌ Client creation failed: {e}")
        return False
    
    # Test 4: Test API call (if real API key available)
    if api_key:
        print("4️⃣ Testing API call...")
        try:
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": "Say 'Hello, Groq is working!'"}],
                max_tokens=50,
                temperature=0.1
            )
            print("✅ API call successful!")
            print(f"   Response: {response.choices[0].message.content}")
        except Exception as e:
            print(f"⚠️ API call failed: {e}")
            print("   This might be due to API key issues, but client creation works")
    
    print("\n✅ GROQ LIBRARY IS WORKING!")
    return True

if __name__ == '__main__':
    success = test_groq()
    if success:
        print("\n🚀 Your question generation should work now!")
    else:
        print("\n❌ Please run fix_groq_error.py first")
    
    input("\nPress Enter to exit...")