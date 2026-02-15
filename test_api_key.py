#!/usr/bin/env python3
"""
Test if your API key is working
"""

import os
from groq import Groq

def test_api_key():
    print("🔑 Testing Your API Key")
    print("=" * 40)
    
    # Read API key from .env file
    api_key = None
    try:
        with open(".env", "r") as f:
            for line in f:
                if line.startswith("GROQ_API_KEY="):
                    api_key = line.split("=", 1)[1].strip()
                    break
    except FileNotFoundError:
        print("❌ .env file not found")
        return
    
    if not api_key:
        print("❌ No API key found in .env file")
        return
    
    print(f"✅ API key found: {api_key[:10]}...")
    
    # Test the API key
    try:
        client = Groq(api_key=api_key)
        print("✅ Groq client initialized")
        
        # Simple test request
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": "Say 'Hello, your API key is working!'"}],
            max_tokens=50
        )
        
        result = response.choices[0].message.content
        print("✅ API test successful!")
        print(f"📝 Response: {result}")
        
        print("\n🎉 Your API key is working perfectly!")
        print("💡 You can now run: python final_generator.py")
        
    except Exception as e:
        print(f"❌ API test failed: {e}")
        
        error_str = str(e).lower()
        if "authentication" in error_str or "401" in error_str:
            print("💡 Your API key is incorrect or expired")
        elif "rate limit" in error_str:
            print("💡 Rate limit reached - wait a few minutes")
        elif "network" in error_str:
            print("💡 Network connection issue")
        else:
            print("💡 Unknown error - check your internet connection")

if __name__ == "__main__":
    test_api_key()