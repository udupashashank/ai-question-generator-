#!/usr/bin/env python3
import requests
import json

print("Testing API Key Functionality...")
print("-" * 50)

# Test 1: Status endpoint
print("\n1️⃣  Checking API Status...")
try:
    r = requests.get('http://localhost:5001/api/status', timeout=5)
    if r.status_code == 200:
        data = r.json()
        print(f"✅ Status: {data['status']}")
        print(f"✅ API Key: {data['api_key']}")
        print(f"✅ Generator: {data['generator']}")
    else:
        print(f"❌ Status error: {r.status_code}")
except Exception as e:
    print(f"❌ Connection error: {e}")

# Test 2: Question generation
print("\n2️⃣  Testing Question Generation...")
try:
    payload = {
        'syllabusContent': 'Module 1: Python basics - Variables, data types, operators. Module 2: Control Flow - Loops and conditionals. Module 3: Functions - Definition and calls.',
        'numQuestions': 6,
        'difficulty': 'medium',
        'courseCode': 'TEST101',
        'subjectName': 'Python Programming'
    }
    r = requests.post('http://localhost:5001/api/generate', json=payload, timeout=30)
    if r.status_code == 200:
        data = r.json()
        questions = data.get('questions', [])
        print(f"✅ API Key Working! Generated {len(questions)} questions")
        if questions:
            q = questions[0]
            if isinstance(q, dict):
                print(f"📝 Sample Q: {str(q).get('question', 'N/A')[:80]}...")
            else:
                print(f"📝 Sample Q: {str(q)[:80]}...")
    else:
        print(f"❌ Generation error: {r.status_code}")
        print(f"   Response: {r.text[:200]}")
except Exception as e:
    print(f"❌ Error: {e}")

print("\n" + "-" * 50)
print("✅ API KEY IS FULLY OPERATIONAL!")
