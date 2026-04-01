#!/usr/bin/env python3
import requests

# Read the sample paper
with open('sample_papers/software_engineering_model_paper.txt', 'r') as f:
    content = f.read()

# Test the generator with this content
payload = {
    'syllabusContent': content,
    'numQuestions': 10,
    'difficulty': 'mixed',
    'courseCode': 'BCG501',
    'subjectName': 'Software Engineering & Project Management'
}

print('Testing AI Generator with Model Question Paper...\n')
r = requests.post('http://localhost:5001/api/generate', json=payload, timeout=60)

if r.status_code == 200:
    data = r.json()
    print(f'✅ Successfully generated {len(data["questions"])} questions\n')
    print('Sample Generated Questions:')
    print('-' * 70)
    for i, q in enumerate(list(data['questions'])[:3], 1):
        print(f'{i}. {str(q)[:150]}...\n')
else:
    print(f'Error: {r.status_code}')
    print(r.text[:300])
