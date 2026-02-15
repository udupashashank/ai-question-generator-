#!/usr/bin/env python3
"""
Simple test to check network connectivity to Groq API
"""

import os
from groq import Groq
import time

def simple_test():
    print("🔍 Testing Network Connection to Groq API")
    print("=" * 50)
    
    # Read API key from .env
    api_key = None
    try:
        with open(".env", "r") as f:
            for line in f:
                if line.startswith("GROQ_API_KEY="):
                    api_key = line.split("=", 1)[1].strip()
                    break
    except:
        print("❌ Could not read .env file")
        return
    
    if not api_key:
        print("❌ No API key found")
        return
    
    print(f"✅ API key loaded: {api_key[:10]}...")
    
    try:
        client = Groq(api_key=api_key)
        print("✅ Groq client created")
        
        print("🔄 Testing simple API call...")
        
        # Very simple request
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": "Hello"}],
            max_tokens=10,
            timeout=30  # 30 second timeout
        )
        
        result = response.choices[0].message.content
        print(f"✅ Success! Response: {result}")
        print("🎉 Network connection is working!")
        
    except Exception as e:
        print(f"❌ Network test failed: {e}")
        print(f"Error type: {type(e).__name__}")
        
        # Specific error handling
        error_str = str(e).lower()
        if "timeout" in error_str:
            print("💡 Connection timeout - try again or check internet")
        elif "connection" in error_str:
            print("💡 Connection refused - try VPN or different network")
        elif "ssl" in error_str:
            print("💡 SSL error - network may be blocking HTTPS")
        elif "dns" in error_str:
            print("💡 DNS error - check DNS settings")
        else:
            print("💡 Try again in a few minutes or use different network")

if __name__ == "__main__":
    simple_test()