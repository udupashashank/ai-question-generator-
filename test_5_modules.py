#!/usr/bin/env python3
"""
Quick test to generate questions for all 5 modules
"""

import requests
import json

# Test data with 5 modules
test_syllabus = """
Module 1: Introduction to Computer Science
Fundamentals of programming, algorithms, data types, variables, control structures.

Module 2: Data Structures
Arrays, linked lists, stacks, queues, trees, graphs, hash tables.

Module 3: Object-Oriented Programming
Classes, objects, inheritance, polymorphism, encapsulation, abstraction.

Module 4: Database Management Systems
Relational databases, SQL, normalization, ACID properties, transactions.

Module 5: Software Engineering
SDLC, testing, debugging, version control, project management, documentation.
"""

def test_5_module_generation():
    print("🧪 Testing 5-Module Question Generation")
    print("=" * 50)
    
    # Prepare request data
    data = {
        "numQuestions": 10,  # 2 per module
        "difficulty": "mixed",
        "syllabusContent": test_syllabus,
        "courseCode": "CS101",
        "subjectName": "Computer Science Fundamentals"
    }
    
    try:
        # Send request to backend
        response = requests.post(
            'http://localhost:5001/api/generate',
            json=data,
            headers={'Content-Type': 'application/json'}
        )
        
        if response.status_code == 200:
            result = response.json()
            
            if result['success']:
                print("✅ SUCCESS! Questions generated for all 5 modules:")
                print("-" * 50)
                print(result['questions'])
                print("-" * 50)
                
                # Show metadata
                metadata = result.get('metadata', {})
                print(f"📊 Modules found: {metadata.get('modules_found', 0)}")
                print(f"📝 Total questions: {metadata.get('num_questions', 0)}")
                print(f"🎯 Difficulty: {metadata.get('difficulty', 'N/A')}")
                
                modules = metadata.get('modules', [])
                print("\n📋 Module breakdown:")
                for module in modules:
                    print(f"   • Module {module['number']}: {module['title']}")
                
            else:
                print(f"❌ Generation failed: {result.get('error', 'Unknown error')}")
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            print(response.text)
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend. Make sure it's running on localhost:5001")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_5_module_generation()