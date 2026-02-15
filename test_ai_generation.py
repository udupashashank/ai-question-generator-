#!/usr/bin/env python3
"""Test AI-powered question generation"""

import requests
import json

# Test data with detailed syllabus
test_data = {
    "numQuestions": 10,
    "difficulty": "mixed",
    "syllabusContent": """
Module 1: Software Engineering Fundamentals
Introduction to software engineering, SDLC phases, software process models including waterfall model, iterative model, spiral model, and agile methodologies like Scrum and Kanban.

Module 2: Requirements Engineering
Requirements elicitation techniques, requirements analysis and modeling, requirements specification using SRS documents, requirements validation and verification, requirements management and traceability.

Module 3: Software Design
Design principles (SOLID, DRY, KISS), design patterns (creational, structural, behavioral), architectural patterns (MVC, layered, microservices), UML diagrams including class diagrams, sequence diagrams, and use case diagrams.

Module 4: Software Testing
Testing fundamentals and levels, unit testing with frameworks, integration testing strategies, system testing and acceptance testing, test-driven development (TDD), behavior-driven development (BDD), test automation tools.

Module 5: Project Management
Project planning and estimation techniques, project scheduling with Gantt charts and PERT, risk management and mitigation, quality management and assurance, configuration management, team management and communication.
    """.strip(),
    "courseCode": "BCG501",
    "subjectName": "Software Engineering & Project Management"
}

print("🤖 Testing AI-Powered Question Generation")
print("="*70)
print(f"📋 Course: {test_data['courseCode']} - {test_data['subjectName']}")
print(f"📊 Difficulty: {test_data['difficulty']}")
print(f"📝 Syllabus length: {len(test_data['syllabusContent'])} characters")
print("="*70 + "\n")

try:
    print("📡 Sending request to backend...")
    response = requests.post(
        'http://localhost:5001/api/generate',
        json=test_data,
        headers={'Content-Type': 'application/json'},
        timeout=60
    )
    
    print(f"📡 Response Status: {response.status_code}\n")
    
    if response.ok:
        result = response.json()
        
        if result.get('success'):
            questions_text = result['questions']
            
            # Check if AI was used or fallback
            if "STRICT 5-MODULE GENERATION" in questions_text:
                print("⚠️  FALLBACK MODE USED (Template-based)")
                print("    AI generation failed, using fallback templates\n")
            else:
                print("✅ AI GENERATION SUCCESSFUL!")
                print("    Questions generated using Groq AI\n")
            
            print("="*70)
            print("GENERATED QUESTIONS:")
            print("="*70)
            print(questions_text[:1500])  # Show first 1500 chars
            print("\n... (truncated for display) ...\n")
            print("="*70)
            
            # Metadata
            metadata = result.get('metadata', {})
            print(f"\n📊 Generation Details:")
            print(f"   • Modules found: {metadata.get('modules_found', 'N/A')}")
            print(f"   • API key configured: {metadata.get('api_key_configured', 'N/A')}")
            print(f"   • Backend version: {metadata.get('backend_version', 'N/A')}")
            
            # Count questions
            q_count = sum(1 for line in questions_text.split('\n') if line.strip().startswith('Q.'))
            print(f"   • Questions generated: {q_count}")
            
            # Check modules
            modules_present = [i for i in range(1, 6) if f"Module-{i}" in questions_text]
            print(f"   • Modules covered: {modules_present}")
            
            if len(modules_present) == 5:
                print("\n✅ All 5 modules successfully covered!")
            else:
                print(f"\n⚠️  Only {len(modules_present)}/5 modules covered")
            
            # Check for specific content
            if "Software Engineering" in questions_text or "Requirements" in questions_text:
                print("✅ Questions contain specific syllabus content")
            else:
                print("⚠️  Questions appear generic")
                
        else:
            print(f"❌ Generation failed: {result.get('error', 'Unknown error')}")
    else:
        print(f"❌ HTTP Error: {response.status_code}")
        print(f"Response: {response.text[:500]}")
        
except requests.exceptions.ConnectionError:
    print("❌ Cannot connect to backend. Is it running on port 5001?")
except requests.exceptions.Timeout:
    print("❌ Request timed out after 60 seconds")
except Exception as e:
    print(f"❌ Error: {e}")

print("\n" + "="*70)
print("🌐 Open http://localhost:5001 in your browser to test the web interface")
print("="*70)
