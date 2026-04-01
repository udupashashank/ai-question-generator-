#!/usr/bin/env python3
import requests
import json

payload = {
    'syllabusContent': '''MODULE-1: Software and Software Engineering, Process Models (Waterfall, Incremental, Evolutionary, Concurrent), Unified Process.
MODULE-2: Requirements Engineering, Use Cases, Requirements Modeling, Data Modeling, Class-Based Modeling.
MODULE-3: Agile Development, Extreme Programming (XP), Agile Processes, Agile Tools.
MODULE-4: Project Management, Contract Management, Risk Evaluation, Cost-benefit analysis.
MODULE-5: Software Quality, Project Estimation, Decomposition Techniques, Empirical Models''',
    'courseCode': 'BCG501',
    'subjectName': 'Software Engineering & Project Management',
    'numQuestions': 10,
    'difficulty': 'medium'
}

try:
    response = requests.post('http://localhost:5001/api/generate', json=payload, timeout=60)
    result = response.json()
    
    print("=" * 80)
    print("GENERATED QUESTIONS")
    print("=" * 80)
    
    if 'questions' in result:
        print(result['questions'])
    else:
        print(json.dumps(result, indent=2))
        
except Exception as e:
    print(f"Error: {e}")
