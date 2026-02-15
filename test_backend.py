#!/usr/bin/env python3
"""
Test script to verify backend functionality
"""

import requests
import json

def test_backend():
    """Test the backend API"""
    base_url = "http://localhost:5000"
    
    print("🧪 Testing Backend API")
    print("=" * 50)
    
    # Test 1: Status check
    print("1. Testing status endpoint...")
    try:
        response = requests.get(f"{base_url}/api/status")
        if response.status_code == 200:
            status = response.json()
            print(f"   ✅ Status: {status['status']}")
            print(f"   ✅ API Key: {status['api_key']}")
            print(f"   ✅ Generator: {status['generator']}")
        else:
            print(f"   ❌ Status check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"   ❌ Status check error: {e}")
        return False
    
    # Test 2: Question generation
    print("\n2. Testing question generation...")
    test_data = {
        "numQuestions": 2,
        "difficulty": "easy",
        "questionTypes": ["mcq", "short"],
        "syllabusContent": "Machine Learning is a subset of artificial intelligence that focuses on algorithms and statistical models. It includes supervised learning, unsupervised learning, and reinforcement learning. Key concepts include neural networks, decision trees, and clustering algorithms.",
        "sampleContent": ""
    }
    
    try:
        response = requests.post(
            f"{base_url}/api/generate",
            json=test_data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                print("   ✅ Question generation successful!")
                print(f"   📝 Generated questions preview:")
                questions = result['questions'][:200] + "..." if len(result['questions']) > 200 else result['questions']
                print(f"   {questions}")
                return True
            else:
                print(f"   ❌ Generation failed: {result.get('error', 'Unknown error')}")
                return False
        else:
            print(f"   ❌ API call failed: {response.status_code}")
            try:
                error_info = response.json()
                print(f"   Error details: {error_info}")
            except:
                print(f"   Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"   ❌ Generation test error: {e}")
        return False

if __name__ == "__main__":
    success = test_backend()
    print("\n" + "=" * 50)
    if success:
        print("🎉 Backend is fully functional!")
        print("✅ Ready to use the web interface at: http://localhost:5000")
    else:
        print("❌ Backend has issues - check the logs above")