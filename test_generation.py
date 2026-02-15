#!/usr/bin/env python3
"""Test question generation with sample syllabus"""

import requests
import json

# Test data
test_data = {
    "numQuestions": 10,
    "difficulty": "mixed",
    "syllabusContent": """
Module 1: Software Engineering Fundamentals
Introduction to software engineering, software process models, waterfall model, iterative model, agile methodologies.

Module 2: Requirements Engineering
Requirements elicitation, requirements analysis, requirements specification, requirements validation, requirements management.

Module 3: Software Design
Design principles, design patterns, architectural patterns, UML diagrams, class diagrams, sequence diagrams.

Module 4: Software Testing
Testing fundamentals, unit testing, integration testing, system testing, test-driven development, test automation.

Module 5: Project Management
Project planning, project scheduling, risk management, quality management, configuration management.
    """.strip(),
    "courseCode": "BCG501",
    "subjectName": "Software Engineering & Project Management"
}

print("🧪 Testing Question Generation...")
print(f"📋 Course: {test_data['courseCode']} - {test_data['subjectName']}")
print(f"📊 Difficulty: {test_data['difficulty']}")
print(f"📝 Syllabus length: {len(test_data['syllabusContent'])} characters")
print("\n" + "="*60 + "\n")

try:
    # Send request to backend
    response = requests.post(
        'http://localhost:5001/api/generate',
        json=test_data,
        headers={'Content-Type': 'application/json'},
        timeout=60
    )
    
    print(f"📡 Response Status: {response.status_code}")
    
    if response.ok:
        result = response.json()
        
        if result.get('success'):
            print("✅ Generation Successful!\n")
            print("="*60)
            print(result['questions'])
            print("="*60)
            
            # Show metadata
            metadata = result.get('metadata', {})
            print(f"\n📊 Metadata:")
            print(f"   - Modules found: {metadata.get('modules_found', 'N/A')}")
            print(f"   - API key configured: {metadata.get('api_key_configured', 'N/A')}")
            print(f"   - Backend version: {metadata.get('backend_version', 'N/A')}")
            
            # Count questions in output
            questions_text = result['questions']
            q_count = sum(1 for line in questions_text.split('\n') if line.strip().startswith('Q.'))
            print(f"   - Questions generated: {q_count}")
            
            # Check for all 5 modules
            modules_present = []
            for i in range(1, 6):
                if f"Module-{i}" in questions_text:
                    modules_present.append(i)
            print(f"   - Modules present: {modules_present}")
            
            if len(modules_present) == 5:
                print("\n✅ All 5 modules covered!")
            else:
                print(f"\n⚠️ Only {len(modules_present)}/5 modules covered")
                
        else:
            print(f"❌ Generation failed: {result.get('error', 'Unknown error')}")
    else:
        print(f"❌ HTTP Error: {response.status_code}")
        print(f"Response: {response.text}")
        
except requests.exceptions.ConnectionError:
    print("❌ Cannot connect to backend. Is it running on port 5001?")
except requests.exceptions.Timeout:
    print("❌ Request timed out. Generation took too long.")
except Exception as e:
    print(f"❌ Error: {e}")
