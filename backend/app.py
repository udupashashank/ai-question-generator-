#!/usr/bin/env python3
"""
AI Question Generator - Optimized Backend
Fast question generation with Bloom's Taxonomy
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import json
import tempfile
from werkzeug.utils import secure_filename
import pdfplumber
from dotenv import load_dotenv
import traceback

# Load environment variables from backend/.env
import pathlib
env_path = pathlib.Path(__file__).parent / '.env'
print(f"📁 Loading .env from: {env_path}")
print(f"📁 File exists: {env_path.exists()}")
load_dotenv(dotenv_path=env_path, override=True)  # override=True to replace existing env vars

app = Flask(__name__, static_folder='../frontend', static_url_path='')

# Configure CORS for frontend connection
CORS(app, 
     origins=["*"], 
     methods=['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS', 'HEAD'],
     allow_headers=['Content-Type', 'Authorization', 'X-Requested-With', 'Accept', 'Origin'],
     supports_credentials=True)

# Configuration
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max file size
ALLOWED_EXTENSIONS = {'pdf', 'txt'}

# Get API key from environment variable
GROQ_API_KEY = os.getenv('GROQ_API_KEY')
if GROQ_API_KEY:
    print(f"🔑 API Key loaded: {GROQ_API_KEY[:20]}...{GROQ_API_KEY[-10:]}")
else:
    print("⚠️ No API key found in environment")

# Serve frontend
@app.route('/')
def serve_frontend():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory(app.static_folder, path)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_pdf_text(pdf_path, max_pages=10):
    """Extract text from PDF file"""
    text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            total_pages = len(pdf.pages)
            pages_to_process = min(total_pages, max_pages)
            
            for i in range(pages_to_process):
                page_text = pdf.pages[i].extract_text()
                if page_text:
                    text += f"\n\n--- Page {i+1} ---\n\n{page_text}"
            
            return text.strip()
    except Exception as e:
        raise Exception(f"Error extracting PDF: {str(e)}")

def extract_modules_from_content(content):
    """Extract modules from syllabus content - Enhanced for 5 modules"""
    modules = []
    
    # Try to identify modules by common patterns
    lines = content.split('\n')
    current_module = None
    module_content = []
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        # Check for module indicators (enhanced patterns)
        module_patterns = ['module', 'unit', 'chapter', 'section', 'part', 'topic']
        if any(keyword in line.lower() for keyword in module_patterns):
            # Save previous module
            if current_module and module_content:
                modules.append({
                    'number': len(modules) + 1,
                    'title': current_module,
                    'content': ' '.join(module_content)
                })
            
            # Start new module
            current_module = line
            module_content = []
        else:
            module_content.append(line)
    
    # Add last module
    if current_module and module_content:
        modules.append({
            'number': len(modules) + 1,
            'title': current_module,
            'content': ' '.join(module_content)
        })
    
    # If no modules found, create 5 artificial modules by splitting content
    if not modules:
        content_parts = content.split('\n\n')
        # Create exactly 5 modules
        parts_per_module = max(1, len(content_parts) // 5)
        
        for i in range(5):
            start_idx = i * parts_per_module
            end_idx = start_idx + parts_per_module if i < 4 else len(content_parts)
            
            module_parts = content_parts[start_idx:end_idx]
            if module_parts:
                modules.append({
                    'number': i + 1,
                    'title': f"Module {i + 1}",
                    'content': ' '.join(module_parts).strip()[:500]  # Increased content length
                })
    
    # Ensure we have exactly 5 modules
    while len(modules) < 5:
        modules.append({
            'number': len(modules) + 1,
            'title': f"Module {len(modules) + 1}",
            'content': content[:200] if content else "General concepts and fundamentals"
        })
    
    return modules[:5]  # Return exactly 5 modules

def generate_fast_questions(syllabus_content, num_questions, difficulty_level, course_code, subject_name, api_key):
    """Generate questions STRICTLY from all 5 modules using optimized Groq API call"""
    
    # Extract modules from content - ENSURE 5 modules
    modules = extract_modules_from_content(syllabus_content)
    
    # Check if API key is available
    if not api_key or api_key.strip() == '':
        print("⚠️ No API key configured. Using fallback mode...")
        return generate_strict_5_module_questions(modules, num_questions, difficulty_level, course_code, subject_name)
    
    try:
        from groq import Groq
        client = Groq(api_key=api_key)
        
        # Create module-specific content for better AI understanding
        module_details = []
        for i, module in enumerate(modules):
            module_details.append(f"MODULE {module['number']}: {module['title']}\nContent: {module['content'][:300]}")
        
        # Create a STRICT prompt for all 5 modules
        prompt = f"""You are creating a university exam question paper. You MUST create questions for ALL 5 MODULES STRICTLY.

COURSE: {course_code} - {subject_name}
DIFFICULTY: {difficulty_level}

SYLLABUS MODULES (YOU MUST USE ALL 5):
{chr(10).join(module_details)}

STRICT REQUIREMENTS:
1. Create EXACTLY 2 questions per module = 10 total questions
2. EVERY module must have questions - NO EXCEPTIONS
3. Each question: 3 parts (a=7 marks, b=8 marks, c=5 marks)
4. Use Bloom's Taxonomy: L1(Remember), L2(Understand), L3(Apply), L4(Analyze), L5(Evaluate), L6(Create)
5. Questions must be specific to each module's content

EXACT FORMAT TO FOLLOW:
                                {course_code}
                Model Question Paper - {subject_name}
Time: 03 Hours                                                    Max. Marks: 100

Note: Answer any FIVE full questions, choosing at least ONE question from each MODULE.

                                Module-1                                    | BL  | Marks
Q.01 | a | [Question specific to Module 1 content]                       | L2  | 07
     | b | [Application question for Module 1]                           | L3  | 08
     | c | [Analysis question for Module 1]                              | L4  | 05
                                   OR
Q.02 | a | [Alternative question for Module 1]                           | L2  | 07
     | b | [Different application for Module 1]                          | L3  | 08
     | c | [Evaluation question for Module 1]                            | L5  | 05

                                Module-2                                    | BL  | Marks
Q.03 | a | [Question specific to Module 2 content]                       | L2  | 07
     | b | [Application question for Module 2]                           | L3  | 08
     | c | [Analysis question for Module 2]                              | L4  | 05
                                   OR
Q.04 | a | [Alternative question for Module 2]                           | L2  | 07
     | b | [Different application for Module 2]                          | L3  | 08
     | c | [Evaluation question for Module 2]                            | L5  | 05

[CONTINUE FOR ALL 5 MODULES - Module-3, Module-4, Module-5]

CRITICAL: You must include all 5 modules. Do not skip any module."""

        print("Generating questions for ALL 5 modules (strict mode)...")
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=2500,  # Increased for all 5 modules
            timeout=35  # Increased timeout
        )
        
        generated_content = response.choices[0].message.content
        
        # Verify all 5 modules are included
        module_count = 0
        for i in range(1, 6):
            if f"Module-{i}" in generated_content:
                module_count += 1
        
        if module_count < 5:
            print(f"⚠️ AI only generated {module_count}/5 modules. Using enhanced fallback...")
            return generate_strict_5_module_questions(modules, num_questions, difficulty_level, course_code, subject_name)
        
        return generated_content
        
    except Exception as e:
        error_msg = str(e)
        print(f"⚠️ Error in AI generation: {error_msg}")
        
        # Check for specific error types
        if 'Invalid API Key' in error_msg or '401' in error_msg:
            print("❌ API Key is invalid or expired. Please update your GROQ_API_KEY in backend/.env")
        elif 'rate_limit' in error_msg.lower():
            print("⚠️ Rate limit exceeded. Using fallback mode...")
        else:
            print(f"⚠️ Unexpected error: {error_msg}")
        
        print("📝 Using fallback question generation...")
        return generate_strict_5_module_questions(modules, num_questions, difficulty_level, course_code, subject_name)

def generate_strict_5_module_questions(modules, num_questions, difficulty_level, course_code="TEST101", subject_name="Test Subject"):
    """Generate questions STRICTLY for all 5 modules - Enhanced fallback"""
    
    questions = f"""                                {course_code}
                Model Question Paper - {subject_name}
Time: 03 Hours                                                    Max. Marks: 100

Note: Answer any FIVE full questions, choosing at least ONE question from each MODULE.

"""
    
    question_num = 1
    
    # Bloom's taxonomy levels for different difficulties
    bloom_levels = {
        'easy': ['L1', 'L2', 'L2'],
        'medium': ['L2', 'L3', 'L4'], 
        'hard': ['L4', 'L5', 'L6'],
        'mixed': ['L2', 'L3', 'L4']
    }
    
    levels = bloom_levels.get(difficulty_level, bloom_levels['mixed'])
    
    # Generate questions for ALL 5 modules STRICTLY
    for module_idx in range(5):
        module = modules[module_idx] if modules and module_idx < len(modules) else {
            'number': module_idx + 1, 
            'title': f'Module {module_idx + 1}',
            'content': 'Core concepts and fundamentals'
        }
        
        questions += f"                                Module-{module['number']}                                    | BL  | Marks\n"
        
        # First question for this module
        questions += f"Q.{question_num:02d} | a | Explain the fundamental concepts and principles of {module['title']}  | {levels[0]}  | 07\n"
        questions += f"     | b | Apply {module['title']} concepts to solve real-world problems        | {levels[1]}  | 08\n"
        questions += f"     | c | Analyze the significance and applications of {module['title']}       | {levels[2]}  | 05\n"
        questions += f"                                   OR\n"
        
        question_num += 1
        
        # Alternative question for this module
        questions += f"Q.{question_num:02d} | a | Define and describe the key components of {module['title']}          | {levels[0]}  | 07\n"
        questions += f"     | b | Demonstrate practical implementations of {module['title']}          | {levels[1]}  | 08\n"
        questions += f"     | c | Evaluate the effectiveness and limitations of {module['title']}     | {levels[2]}  | 05\n"
        
        question_num += 1
        questions += "\n"
    
    questions += f"\n**STRICT 5-MODULE GENERATION**: All 5 modules covered. Total questions: {question_num-1}\n"
    questions += f"**Difficulty Level**: {difficulty_level.upper()}\n"
    questions += f"**Bloom's Taxonomy**: {', '.join(levels)}\n"
    
    return questions

def generate_fallback_questions(modules, num_questions, difficulty_level, course_code="TEST101", subject_name="Test Subject"):
    """Fallback questions when AI is unavailable - ALL 5 MODULES"""
    
    questions = f"""                                {course_code}
                Model Question Paper - {subject_name}
Time: 03 Hours                                                    Max. Marks: 100

Note: Answer any FIVE full questions, choosing at least ONE question from each MODULE.

"""
    
    question_num = 1
    
    # Generate questions for ALL 5 modules
    for module_idx in range(5):
        module = modules[module_idx] if modules and module_idx < len(modules) else {'number': module_idx + 1, 'title': f'Module {module_idx + 1}'}
        
        questions += f"                                Module-{module['number']}                                    | BL  | Marks\n"
        
        # First question for this module
        questions += f"Q.{question_num:02d} | a | Explain the key concepts in {module['title']}                        | L2  | 07\n"
        questions += f"     | b | Apply {module['title']} concepts to solve problems                   | L3  | 08\n"
        questions += f"     | c | Analyze the importance of {module['title']} in the field            | L4  | 05\n"
        questions += f"                                   OR\n"
        
        question_num += 1
        
        # Alternative question for this module
        questions += f"Q.{question_num:02d} | a | Define and describe {module['title']} fundamentals                   | L2  | 07\n"
        questions += f"     | b | Demonstrate practical applications of {module['title']}             | L3  | 08\n"
        questions += f"     | c | Evaluate the effectiveness of {module['title']} methods            | L5  | 05\n"
        
        question_num += 1
        questions += "\n"
    
    questions += f"\n**Note**: Questions generated for all 5 modules. Total questions: {question_num-1}\n"
    
    return questions

@app.route('/api/status', methods=['GET'])
def check_status():
    """API endpoint to check backend status"""
    try:
        # Check if API key is configured
        api_key_status = "configured" if GROQ_API_KEY else "missing"
        
        # Check if generator is available
        try:
            from groq import Groq
            generator_status = "available"
        except ImportError:
            generator_status = "fallback"
        
        return jsonify({
            'status': 'online',
            'api_key': api_key_status,
            'generator': generator_status,
            'message': 'Optimized Backend - Fast Question Generation',
            'version': '4.0.0',
            'features': [
                'Fast Question Generation',
                'Bloom\'s Taxonomy',
                'Module Distribution',
                'File Upload Support',
                'Optimized Performance'
            ],
            'cors_enabled': True
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

@app.route('/api/generate', methods=['POST'])
def generate_questions():
    """API endpoint to generate questions quickly"""
    try:
        # Get JSON data
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Extract parameters
        num_questions = int(data.get('numQuestions', 8))  # Reduced default for speed
        difficulty = data.get('difficulty', 'mixed')
        syllabus_content = data.get('syllabusContent', '').strip()
        course_code = data.get('courseCode', 'TEST101').strip()
        subject_name = data.get('subjectName', 'Test Subject').strip()
        
        # Validation
        if not syllabus_content:
            return jsonify({'error': 'Syllabus content is required'}), 400
        
        if num_questions < 4 or num_questions > 20:
            return jsonify({'error': 'Number of questions must be between 4 and 20 for optimal performance'}), 400
        
        # Generate questions using optimized function
        questions = generate_fast_questions(
            syllabus_content,
            num_questions,
            difficulty,
            course_code,
            subject_name,
            GROQ_API_KEY
        )
        
        # Extract modules for metadata
        modules = extract_modules_from_content(syllabus_content)
        
        return jsonify({
            'success': True,
            'questions': questions,
            'metadata': {
                'num_questions': num_questions,
                'difficulty': difficulty,
                'syllabus_length': len(syllabus_content),
                'modules_found': len(modules),
                'modules': [{'number': m['number'], 'title': m['title']} for m in modules],
                'api_key_configured': bool(GROQ_API_KEY),
                'backend_version': '4.0.0',
                'generation_time': 'optimized',
                'format': 'academic'
            }
        })
        
    except Exception as e:
        print(f"Error in generate_questions: {str(e)}")
        print(traceback.format_exc())
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/upload', methods=['POST', 'OPTIONS'])
def upload_file():
    """API endpoint to handle file uploads"""
    print(f"Upload request received - Method: {request.method}")
    
    # Handle CORS preflight request
    if request.method == 'OPTIONS':
        response = jsonify({'status': 'ok'})
        response.headers.add('Access-Control-Allow-Origin', '*')
        response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization,X-Requested-With,Accept,Origin')
        response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
        return response, 200
    
    try:
        if 'file' not in request.files:
            return jsonify({'success': False, 'error': 'No file provided'}), 400
        
        file = request.files['file']
        file_type = request.form.get('type', 'syllabus')
        
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'success': False, 'error': 'Only PDF and TXT files are allowed'}), 400
        
        # Save file temporarily
        filename = secure_filename(file.filename)
        temp_path = os.path.join(tempfile.gettempdir(), filename)
        file.save(temp_path)
        
        try:
            # Extract text based on file type
            if filename.lower().endswith('.pdf'):
                text_content = extract_pdf_text(temp_path)
            else:
                with open(temp_path, 'r', encoding='utf-8') as f:
                    text_content = f.read()
            
            # Clean up temp file
            os.remove(temp_path)
            
            return jsonify({
                'success': True,
                'content': text_content,
                'filename': filename,
                'type': file_type,
                'size': len(text_content)
            })
            
        except Exception as e:
            # Clean up temp file on error
            if os.path.exists(temp_path):
                os.remove(temp_path)
            raise e
            
    except Exception as e:
        print(f"Error in upload_file: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# Add global CORS handler for all routes
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization,X-Requested-With,Accept,Origin')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    response.headers.add('Access-Control-Allow-Credentials', 'true')
    return response

@app.route('/api/health', methods=['GET'])
def health_check():
    """Simple health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'AI Question Generator - Optimized Backend',
        'version': '4.0.0',
        'features': ['Fast Generation', 'File Upload', 'Bloom\'s Taxonomy'],
        'performance': 'optimized'
    })

if __name__ == '__main__':
    # Check configuration
    if not GROQ_API_KEY:
        print("WARNING: GROQ_API_KEY not found in environment variables!")
        print("Please add your API key to the .env file:")
        print("GROQ_API_KEY=your_api_key_here")
        print("\nRunning in fallback mode...")
    else:
        print("✅ API key configured")
    
    # Check if Groq is available
    try:
        from groq import Groq
        print("✅ Groq library available")
    except ImportError:
        print("⚠ Groq library not found, using fallback mode")
    
    print(f"\n🚀 Starting Optimized Backend Server...")
    print(f"⚡ Features: Fast Generation, Bloom's Taxonomy, File Upload")
    print(f"🔧 API Status: http://localhost:5001/api/status")
    print(f"🔧 Health Check: http://localhost:5001/api/health")
    print(f"📡 CORS enabled for all origins")
    print(f"⚡ Performance: Optimized for speed")
    
    app.run(debug=True, host='0.0.0.0', port=5001)