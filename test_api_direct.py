#!/usr/bin/env python3
"""Direct API key test"""

from groq import Groq
import sys
import os
from dotenv import load_dotenv

# Load API key from environment
load_dotenv('backend/.env')
api_key = os.getenv('GROQ_API_KEY')

if not api_key:
    print("❌ ERROR: GROQ_API_KEY not found in backend/.env")
    print("Please add your API key to backend/.env file")
    sys.exit(1)

print(f"🔑 Testing API Key: {api_key[:20]}...{api_key[-10:]}")
print("="*60)

try:
    client = Groq(api_key=api_key)
    
    print("📡 Sending test request to Groq API...")
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": "Say 'API key is working!' in exactly 5 words."}
        ],
        max_tokens=20,
        temperature=0.5
    )
    
    result = response.choices[0].message.content
    print(f"✅ SUCCESS! API Response: {result}")
    print(f"✅ Model used: {response.model}")
    print(f"✅ Tokens used: {response.usage.total_tokens}")
    print("\n🎉 Your API key is VALID and WORKING!")
    
except Exception as e:
    error_msg = str(e)
    print(f"❌ ERROR: {error_msg}")
    
    if "Invalid API Key" in error_msg or "401" in error_msg:
        print("\n🔴 The API key is INVALID or EXPIRED")
        print("\n📝 To fix this:")
        print("   1. Go to https://console.groq.com/keys")
        print("   2. Create a new API key")
        print("   3. Update backend/.env with: GROQ_API_KEY=your_new_key")
    elif "rate_limit" in error_msg.lower():
        print("\n⚠️ Rate limit exceeded. Wait a moment and try again.")
    elif "timeout" in error_msg.lower():
        print("\n⚠️ Request timed out. Check your internet connection.")
    else:
        print(f"\n⚠️ Unexpected error: {error_msg}")
    
    sys.exit(1)
