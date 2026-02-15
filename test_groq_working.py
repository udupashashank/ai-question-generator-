#!/usr/bin/env python3
"""Test if Groq API key is working"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv('backend/.env')

GROQ_API_KEY = os.getenv('GROQ_API_KEY')

print("Testing Groq API Key...")
print(f"API Key found: {'Yes' if GROQ_API_KEY else 'No'}")
print(f"API Key length: {len(GROQ_API_KEY) if GROQ_API_KEY else 0} characters")

if GROQ_API_KEY:
    try:
        from groq import Groq
        client = Groq(api_key=GROQ_API_KEY)
        
        print("\nTesting API connection...")
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": "Say 'API is working!' in exactly 3 words."}],
            temperature=0.5,
            max_tokens=10
        )
        
        result = response.choices[0].message.content
        print(f"✅ API Response: {result}")
        print("✅ Your Groq API key is working perfectly!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("❌ API key may be invalid or expired")
else:
    print("❌ No API key found in .env file")
