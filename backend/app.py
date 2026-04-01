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
    """Extract modules from syllabus content - Enhanced for proper MODULE-N parsing"""
    modules = []
    
    # First, try to split by MODULE-N: pattern
    import re
    module_pattern = r'MODULE[_-]?(\d+)[:\s]+(.*?)(?=MODULE|$)'
    matches = re.findall(module_pattern, content, re.IGNORECASE | re.DOTALL)
    
    if matches and len(matches) >= 5:
        # Successfully found MODULE-N pattern
        for match in matches[:5]:
            module_number = int(match[0]) if match[0].isdigit() else len(modules) + 1
            module_content = match[1].strip()
            # Extract first 200 chars as title, rest as content
            lines = module_content.split('\n')
            title = lines[0] if lines else f"Module {module_number}"
            full_content = ' '.join(lines).strip()
            
            modules.append({
                'number': module_number,
                'title': title[:100],  # Limit title to 100 chars
                'content': full_content
            })
    
    # If MODULE pattern didn't work, try traditional parsing
    if not modules or len(modules) < 5:
        modules = []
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
    
    # If still no modules found, create 5 artificial modules by splitting content
    if not modules or len(modules) < 5:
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
            # Use more content - first 500 chars instead of 300
            content_preview = module['content'][:500].replace('\n', ' ')
            module_details.append(f"MODULE {module['number']}: {module['title']}\n{content_preview}")
        
        # Create a much better prompt that generates REAL questions based on content
        prompt = f"""You are an expert university professor creating a professional exam question paper. Your task is to generate SPECIFIC, DETAILED questions based on the actual syllabus content provided below. DO NOT use generic templates - every question must reference actual concepts, techniques, models, or topics from the syllabus.

COURSE: {course_code} - {subject_name}
DIFFICULTY LEVEL: {difficulty_level.upper()}
EXAM TIME: 3 hours | TOTAL MARKS: 100

SYLLABUS CONTENT BY MODULE:
{chr(10).join(module_details)}

TASK REQUIREMENTS:
1. Generate EXACTLY 2 questions for EACH module (10 questions total)
2. Each question must have 3 sub-parts:
   - Part (a): 7 marks - Knowledge/Understanding level (L2)
   - Part (b): 8 marks - Application/Analysis level (L3) 
   - Part (c): 5 marks - Evaluation/Synthesis level (L4-L5)
3. Every question MUST include specific concepts, terms, tools, or frameworks from the module content
4. Questions should progressively test deeper Bloom's Taxonomy levels
5. Use real-world scenarios where appropriate to demonstrate application
6. Ensure variety in question types across the 2 questions per module

IMPORTANT GUIDELINES FOR QUESTION GENERATION:
- DO NOT write generic questions like "Explain the concepts of Module X"
- DO write specific questions like "Explain the Waterfall model and contrast it with Spiral model" or "Describe the Agile methodology with XP practices"
- Extract KEY TOPICS from each module: Look for process models, frameworks, techniques, standards, methodologies mentioned
- Use actual course content terminology in your questions
- Make questions academically rigorous and exam-appropriate
- Every question should test understanding of ACTUAL course material, not generic knowledge

OUTPUT FORMAT - FOLLOW EXACTLY:
                                {course_code}
                Model Question Paper - {subject_name}
Time: 03 Hours                                                    Max. Marks: 100

Note: Answer any FIVE full questions, choosing at least ONE question from each MODULE.

                                Module-1                                    | BL  | Marks
Q.01 | a | [SPECIFIC question #1 for Module 1 - use actual topic names]        | L2  | 07
     | b | [Application/Analysis question #1 for Module 1 with example]        | L3  | 08
     | c | [Evaluation question #1 for Module 1 - compare or synthesize]       | L4  | 05
                                   OR
Q.02 | a | [SPECIFIC question #2 for Module 1 - different topic from Q.01]     | L2  | 07
     | b | [Application/Analysis question #2 for Module 1]                     | L3  | 08
     | c | [Evaluation question #2 for Module 1]                              | L4  | 05

[Continue similarly for Module-2, Module-3, Module-4, Module-5]

CRITICAL REMINDERS:
✓ Use SPECIFIC TOPIC NAMES from syllabus in questions
✓ DO NOT include "Module X:" text inside question content
✓ Make questions progressively harder from (a) to (c)
✓ Include all 5 modules with 2 questions each
✓ Reference actual concepts like models, processes, frameworks, standards
✓ Questions should be answerable using the syllabus content provided"""

        print("🚀 Generating professional questions with Groq AI...")
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=3000,
            timeout=40
        )
        
        generated_content = response.choices[0].message.content
        print("✅ AI questions generated successfully")
        
        # Verify all 5 modules are included
        module_count = sum(1 for i in range(1, 6) if f"Module-{i}" in generated_content)
        
        if module_count < 5:
            print(f"⚠️ AI generated {module_count}/5 modules. Using enhanced fallback...")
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

def extract_key_concepts(content, max_concepts=3):
    """Extract key concepts and keywords from module content"""
    if not content:
        return ["fundamental concepts", "core principles", "key methodologies"]
    
    # Look for specific patterns and keywords
    keywords = {
        'Waterfall': 'Waterfall model',
        'Incremental': 'Incremental process',
        'Evolutionary': 'Evolutionary models',
        'Concurrent': 'Concurrent programming',
        'Unified Process': 'Unified Process model',
        'Requirements': 'Requirements engineering',
        'Use Cases': 'Use case modeling',
        'UML': 'UML modeling',
        'Agile': 'Agile methodology',
        'XP': 'Extreme Programming',
        'Project Management': 'Project management',
        'Risk': 'Risk evaluation',
        'Quality': 'Software quality',
        'Estimation': 'Project estimation',
        'Testing': 'Software testing',
        'SDLC': 'Software development lifecycle',
        'Documentation': 'Software documentation',
        'Maintenance': 'Software maintenance'
    }
    
    found_concepts = []
    for keyword, concept in keywords.items():
        if keyword.lower() in content.lower():
            found_concepts.append(concept)
    
    # If no specific keywords found, extract first meaningful phrase
    if not found_concepts:
        words = content.split()
        # Find phrases with 2-3 words that might be concepts
        for i in range(len(words) - 1):
            phrase = f"{words[i]} {words[i+1]}"
            if len(phrase) > 5 and not any(char.isdigit() for char in phrase):
                found_concepts.append(phrase)
                if len(found_concepts) >= max_concepts:
                    break
    
    # Remove duplicates while preserving order
    concepts = list(dict.fromkeys(found_concepts))[:max_concepts]
    
    return concepts if concepts else ["Software engineering", "Process models", "System design"]

def generate_strict_5_module_questions(modules, num_questions, difficulty_level, course_code="TEST101", subject_name="Test Subject"):
    """Generate questions STRICTLY for all 5 modules - Enhanced with actual content"""
    
    questions = f"""                                {course_code}
                Model Question Paper - {subject_name}
Time: 03 Hours                                                    Max. Marks: 100

Note: Answer any FIVE full questions, choosing at least ONE question from each MODULE.

"""
    
    question_num = 1
    
    # Bloom's taxonomy questions mapped to difficulty
    question_templates = {
        'easy': {
            'a': lambda topic: f"Define and explain the key concepts of {topic} and its scope",
            'b': lambda topic: f"List and describe the main characteristics and components of {topic}",
            'c': lambda topic: f"Identify the purpose and objectives of {topic} in software development"
        },
        'medium': {
            'a': lambda topic: f"Compare and contrast different approaches in {topic} with suitable examples",
            'b': lambda topic: f"Analyze how {topic} can be applied to solve real-world project problems",
            'c': lambda topic: f"Evaluate the strengths and limitations of {topic} in practice"
        },
        'hard': {
            'a': lambda topic: f"Critically analyze the evolution and effectiveness of {topic} frameworks",
            'b': lambda topic: f"Design an integrated approach combining multiple aspects of {topic} for a complex scenario",
            'c': lambda topic: f"Synthesize and justify optimal strategies for implementing {topic} in different contexts"
        },
        'mixed': {
            'a': lambda topic: f"Explain the fundamental concepts, principles and terminology of {topic}",
            'b': lambda topic: f"Apply {topic} to analyze and solve practical software engineering problems",
            'c': lambda topic: f"Critically evaluate and compare different implementations of {topic} with justification"
        }
    }
    
    # Bloom's taxonomy levels for different difficulties
    bloom_levels = {
        'easy': ['L1', 'L2', 'L2'],
        'medium': ['L2', 'L3', 'L4'], 
        'hard': ['L4', 'L5', 'L6'],
        'mixed': ['L2', 'L3', 'L4']
    }
    
    templates = question_templates.get(difficulty_level, question_templates['mixed'])
    levels = bloom_levels.get(difficulty_level, bloom_levels['mixed'])
    
    # Generate questions for ALL 5 modules STRICTLY using actual content
    for module_idx in range(5):
        module = modules[module_idx] if modules and module_idx < len(modules) else {
            'number': module_idx + 1, 
            'title': f'Module {module_idx + 1}',
            'content': 'Core concepts and fundamentals'
        }
        
        module_title = module['title']
        module_number = module['number']
        module_content = module.get('content', '')
        
        # Extract key concepts from module content
        key_concepts = extract_key_concepts(module_content)
        topic_1 = key_concepts[0] if len(key_concepts) > 0 else module_title
        topic_2 = key_concepts[1] if len(key_concepts) > 1 else f"{module_title} applications"
        
        questions += f"                                Module-{module_number}                                    | BL  | Marks\n"
        
        # First question for this module - Using actual topics
        q_text_a = templates['a'](topic_1)
        q_text_b = templates['b'](topic_1)
        q_text_c = templates['c'](topic_1)
        
        questions += f"Q.{question_num:02d} | a | {q_text_a[:75]:<75} | {levels[0]}  | 07\n"
        questions += f"     | b | {q_text_b[:75]:<75} | {levels[1]}  | 08\n"
        questions += f"     | c | {q_text_c[:75]:<75} | {levels[2]}  | 05\n"
        questions += f"                                   OR\n"
        
        question_num += 1
        
        # Alternative question for this module - Using second topic from module
        q_text_a2 = templates['a'](topic_2)
        q_text_b2 = templates['b'](topic_2)
        q_text_c2 = templates['c'](topic_2)
        
        questions += f"Q.{question_num:02d} | a | {q_text_a2[:75]:<75} | {levels[0]}  | 07\n"
        questions += f"     | b | {q_text_b2[:75]:<75} | {levels[1]}  | 08\n"
        questions += f"     | c | {q_text_c2[:75]:<75} | {levels[2]}  | 05\n"
        
        question_num += 1
        questions += "\n"
    
    questions += f"\n**Generated using fallback mode**: Questions based on {difficulty_level} difficulty.\n"
    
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