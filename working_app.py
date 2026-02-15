from flask import Flask, send_from_directory, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return send_from_directory('.', 'index.html')

@app.route('/<path:filename>')
def static_files(filename):
    return send_from_directory('.', filename)

@app.route('/api/status')
def status():
    return jsonify({'status': 'online', 'message': 'Server running'})

@app.route('/api/generate', methods=['POST'])
def generate():
    data = request.get_json()
    
    # Create simple demo questions
    num_questions = data.get('numQuestions', 5)
    syllabus_content = data.get('syllabusContent', '')
    
    if not syllabus_content:
        return jsonify({'success': False, 'error': 'No content provided'})
    
    questions = f"""GENERATED QUESTIONS
==================

Based on your syllabus content ({len(syllabus_content)} characters):

"""
    
    for i in range(1, int(num_questions) + 1):
        questions += f"""Question {i}: Explain the key concepts from the provided syllabus material.

"""
    
    return jsonify({'success': True, 'questions': questions})

if __name__ == '__main__':
    print("🚀 Server starting at http://localhost:5000")
    app.run(debug=True, port=5000, host='0.0.0.0')