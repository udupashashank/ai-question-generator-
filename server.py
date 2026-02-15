#!/usr/bin/env python3
"""
Enhanced Flask Backend for AI Question Generator
Fully integrated frontend-backend connection with robust error handling
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import json
import tempfile
from werkzeug.utils import secure_filename
import traceback
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Configuration
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
ALLOWED_EXTENSIONS = {'pdf', 'txt'}

# Get API key from environment variable
GROQ_API_KEY = os.getenv('GROQ_API_KEY')

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_pdf_text(pdf_path, max_pages=10):
    """Extract text from PDF file"""
    try:
        import pdfplumber
        text = ""
        with pdfplumber.open(pdf_path) as pdf:
            total_pages = len(pdf.pages)
            pages_to_process = min(total_pages, max_pages)
            
            for i in range(pages_to_process):
                page_text = pdf.pages[i].extract_text()
                if page_text:
                    text += f"\n\n--- Page {i+1} ---\n\n{page_text}"
            
            return text.strip()
    except ImportError:
        raise Exception("pdfplumber not installed. Install with: pip install pdfplumber")
    except Exception as e:
        raise Exception(f"Error extracting PDF: {str(e)}")

def generate_questions_with_ai(context_text, num_questions, difficulty_level, question_types, sample_content):
    """Generate questions using AI with your existing generator"""
    
    try:
        # Check if API key is available
        if not GROQ_API_KEY:
            raise Exception("API key not configured. Please set GROQ_API_KEY in .env file")
        
        # Try to import and use your existing generator
        try:
            from final_generator import generate_questions
            
            # Convert question_types list to string format
            if isinstance(question_types, list):
                type_descriptions = []
                if 'mcq' in question_types:
                    type_descriptions.append('Multiple Choice Questions')
                if 'short' in question_types:
                    type_descriptions.append('Short Answer Questions (5-7 marks each)')
                if 'long' in question_types:
                    type_descriptions.append('Long Answer Questions (10-15 marks each)')
                question_types_str = ', '.join(type_descriptions)
            else:
                question_types_str = str(question_types)
            
            # Generate questions using your existing function
            questions = generate_questions(
                context_text,
                num_questions,
                difficulty_level,
                question_types_str,
                GROQ_API_KEY
            )
            
            return questions
            
        except ImportError:
            # Fallback: Use direct Groq API call
            return generate_with_groq_direct(context_text, num_questions, difficulty_level, question_types, sample_content)
            
    except Exception as e:
        error_str = str(e).lower()
        if "authentication" in error_str or "401" in error_str:
            raise Exception("Invalid API key. Please check your GROQ_API_KEY in .env file")
        elif "rate limit" in error_str or "429" in error_str:
            raise Exception("Rate limit exceeded. Please wait a few minutes and try again")
        elif "network" in error_str or "connection" in error_str:
            raise Exception("Network connection error. Please check internet connection")
        elif "timeout" in error_str:
            raise Exception("Request timeout. Please try again with shorter content")
        else:
            raise Exception(f"AI generation error: {str(e)}")

def generate_with_groq_direct(context_text, num_questions, difficulty_level, question_types, sample_content):
    """Direct Groq API call as fallback"""
    try:
        from groq import Groq
        
        client = Groq(api_key=GROQ_API_KEY)
        
        # Limit context to avoid token limits
        limited_context = context_text[:6000]
        
        # Build question types string
        type_descriptions = []
        if 'mcq' in question_types:
            type_descriptions.append('Multiple Choice Questions (4 options, indicate correct answer)')
        if 'short' in question_types:
            type_descriptions.append('Short Answer Questions (5-7 marks each)')
        if 'long' in question_types:
            type_descriptions.append('Long Answer Questions (10-15 marks each)')
        
        question_types_str = ', '.join(type_descriptions)
        
        # Create enhanced prompt
        prompt = f"""You are an expert university examiner. Create a professional question paper based on the provided syllabus content.

REQUIREMENTS:
- Generate exactly {num_questions} questions
- Difficulty Level: {difficulty_level}
- Question Types: {question_types_str}
- Use ONLY the provided syllabus content below
- Number each question clearly (1, 2, 3, etc.)
- For MCQs: Provide 4 options (A, B, C, D) and indicate correct answer
- For Short Answer: Specify marks (5-7) and expected answer approach
- For Long Answer: Specify marks (10-15) and detailed answer approach

SYLLABUS CONTENT:
{limited_context}

{f"SAMPLE QUESTIONS FOR REFERENCE: {sample_content[:1000]}" if sample_content else ""}

Generate exactly {num_questions} high-quality examination questions now:"""

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",  # Faster model
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=1500,  # Reduced tokens for speed
            timeout=15  # Add timeout
        )
        
        return response.choices[0].message.content
        
    except ImportError:
        raise Exception("Groq library not installed. Install with: pip install groq")
    except Exception as e:
        raise Exception(f"Direct API call failed: {str(e)}")

def generate_fallback_questions(context_text, num_questions, difficulty_level, question_types, sample_content):
    """Enhanced fallback question generator"""
    
    difficulty_map = {
        'easy': 'Easy level (Remember and Understand concepts)',
        'medium': 'Medium level (Apply and Analyze concepts)',
        'hard': 'Hard level (Evaluate and Create solutions)',
        'mixed': 'Mixed difficulty (all Bloom\'s taxonomy levels)'
    }
    
    type_map = {
        'mcq': 'Multiple Choice Questions',
        'short': 'Short Answer Questions (5-7 marks)',
        'long': 'Long Answer Questions (10-15 marks)'
    }
    
    selected_types = ', '.join([type_map[t] for t in question_types])
    
    # Extract key terms from content
    content_words = context_text.lower().split()
    key_terms = list(set([word for word in content_words if len(word) > 4]))[:15]
    
    questions = f"""🎓 EXAMINATION QUESTIONS (FALLBACK MODE)
================================================

📋 Configuration:
• Number of Questions: {num_questions}
• Difficulty: {difficulty_map.get(difficulty_level, 'Mixed difficulty')}
• Types: {selected_types}
• Syllabus Content: {len(context_text)} characters
• Sample Content: {len(sample_content)} characters

⚠️ NOTE: This is fallback mode. For AI-generated questions, ensure:
   1. GROQ_API_KEY is set in .env file
   2. Internet connection is available
   3. Required libraries are installed

EXAMINATION QUESTIONS:
=====================

"""

    question_count = 0
    for i in range(1, int(num_questions) + 1):
        if question_count >= num_questions:
            break
            
        # Distribute question types
        if 'mcq' in question_types and (i <= num_questions // 2 or len(question_types) == 1):
            term = key_terms[i % len(key_terms)] if key_terms else 'concept'
            questions += f"""Question {i}: [Multiple Choice - 2 marks]
Based on the syllabus content, which statement about "{term}" is most accurate?

A) It is a basic foundational element of the subject
B) It represents an advanced application requiring deep understanding ✓
C) It is primarily used for theoretical analysis only
D) It has limited practical relevance in modern contexts

Correct Answer: B
Explanation: This tests understanding of key concepts from the syllabus.

"""
        elif 'short' in question_types:
            term = key_terms[i % len(key_terms)] if key_terms else 'main concepts'
            questions += f"""Question {i}: [Short Answer - 6 marks]
Explain the significance of "{term}" as covered in the syllabus. Provide specific examples and demonstrate your understanding of its applications.

Expected Answer Approach:
• Define the concept clearly (2 marks)
• Explain its significance and relevance (2 marks)
• Provide practical examples from syllabus (2 marks)

"""
        elif 'long' in question_types:
            questions += f"""Question {i}: [Long Answer - 12 marks]
Critically analyze the key concepts presented in the syllabus content. Discuss their theoretical foundations, practical applications, and broader implications in the field.

Expected Answer Approach:
• Comprehensive theoretical analysis (4 marks)
• Critical evaluation with supporting evidence (4 marks)
• Discussion of practical applications and examples (2 marks)
• Analysis of broader implications and future scope (2 marks)

"""
        question_count += 1

    questions += f"""
═══════════════════════════════════════════════════════════
📝 Generated using AI Question Generator (Fallback Mode)
⏰ Timestamp: {json.dumps({"timestamp": "server-generated"})}
🔧 To enable AI generation: Configure GROQ_API_KEY in .env file
═══════════════════════════════════════════════════════════
"""
    
    return questions

# Routes
@app.route('/')
def index():
    """Serve the main HTML page"""
    return send_from_directory('.', 'index.html')

@app.route('/<path:filename>')
def serve_static(filename):
    """Serve static files (CSS, JS, etc.)"""
    return send_from_directory('.', filename)

@app.route('/api/status', methods=['GET'])
def check_status():
    """API endpoint to check backend status"""
    try:
        # Check API key status
        api_key_status = "configured" if GROQ_API_KEY else "missing"
        
        # Check generator availability
        generator_status = "fallback"
        try:
            from final_generator import generate_questions
            generator_status = "available"
        except ImportError:
            pass
        
        # Check Groq library
        groq_available = False
        try:
            import groq
            groq_available = True
        except ImportError:
            pass
        
        return jsonify({
            'status': 'online',
            'api_key': api_key_status,
            'generator': generator_status,
            'groq_library': groq_available,
            'message': 'Backend is running successfully'
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

@app.route('/api/generate', methods=['POST'])
def generate_questions():
    """API endpoint to generate questions"""
    try:
        # Get and validate form data
        data = request.get_json()
        
        if not data:
            return jsonify({'success': False, 'error': 'No data provided'}), 400
        
        # Extract parameters with validation
        num_questions = int(data.get('numQuestions', 5))
        difficulty = data.get('difficulty', 'mixed')
        question_types = data.get('questionTypes', ['mcq'])
        syllabus_content = data.get('syllabusContent', '').strip()
        sample_content = data.get('sampleContent', '').strip()
        
        # Validation
        if not syllabus_content:
            return jsonify({'success': False, 'error': 'Syllabus content is required'}), 400
        
        if not question_types:
            return jsonify({'success': False, 'error': 'At least one question type must be selected'}), 400
        
        if num_questions < 1 or num_questions > 20:
            return jsonify({'success': False, 'error': 'Number of questions must be between 1 and 20'}), 400
        
        if len(syllabus_content) < 50:
            return jsonify({'success': False, 'error': 'Syllabus content too short (minimum 50 characters)'}), 400
        
        # Generate questions
        try:
            questions = generate_questions_with_ai(
                syllabus_content,
                num_questions,
                difficulty,
                question_types,
                sample_content
            )
            generation_mode = "AI"
        except Exception as ai_error:
            print(f"AI generation failed: {ai_error}")
            questions = generate_fallback_questions(
                syllabus_content,
                num_questions,
                difficulty,
                question_types,
                sample_content
            )
            generation_mode = "Fallback"
        
        return jsonify({
            'success': True,
            'questions': questions,
            'metadata': {
                'num_questions': num_questions,
                'difficulty': difficulty,
                'question_types': question_types,
                'syllabus_length': len(syllabus_content),
                'sample_length': len(sample_content),
                'has_sample': bool(sample_content),
                'generation_mode': generation_mode,
                'api_key_configured': bool(GROQ_API_KEY)
            }
        })
        
    except ValueError as e:
        return jsonify({'success': False, 'error': f'Invalid input: {str(e)}'}), 400
    except Exception as e:
        print(f"Error in generate_questions: {str(e)}")
        print(traceback.format_exc())
        return jsonify({
            'success': False,
            'error': f'Server error: {str(e)}'
        }), 500

@app.route('/api/template/<template_name>', methods=['GET'])
def get_template(template_name):
    """API endpoint to get sample question paper templates"""
    try:
        template_file = f'sample_papers/{template_name}_sample.txt'
        
        if os.path.exists(template_file):
            with open(template_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Extract syllabus content based on template
            syllabus_content = get_template_syllabus(template_name)
            
            return jsonify({
                'success': True,
                'name': template_name.replace('_', ' ').title(),
                'content': content,
                'syllabus': syllabus_content
            })
        else:
            return jsonify({'success': False, 'error': 'Template not found'}), 404
            
    except Exception as e:
        print(f"Error loading template: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

def get_template_syllabus(template_name):
    """Get syllabus content for templates"""
    syllabi = {
        'computer_science': """Computer Science Fundamentals: Data Structures (Arrays, Linked Lists, Stacks, Queues, Trees, Graphs), Algorithms (Sorting algorithms like Bubble Sort, Selection Sort, Insertion Sort, Merge Sort, Quick Sort; Searching algorithms like Linear Search, Binary Search; Recursion and Dynamic Programming), Object-Oriented Programming (Classes, Objects, Inheritance, Polymorphism, Encapsulation, Abstraction), Database Management Systems (Normalization, SQL queries, Transactions), Software Engineering (SDLC, Design patterns, Testing methodologies), Computer Networks (OSI model, TCP/IP, HTTP/HTTPS), Operating Systems (Process management, Memory management, File systems).""",
        
        'mathematics': """Mathematics: Calculus (Limits and Continuity, Derivatives and their applications, Integration techniques, Definite and indefinite integrals, Applications of derivatives in optimization), Algebra (Linear equations, Matrices and determinants, Quadratic equations, Polynomial equations, Complex numbers), Geometry (Coordinate geometry, Trigonometry, Analytical geometry, Vector algebra), Statistics and Probability (Descriptive statistics, Probability distributions, Hypothesis testing, Regression analysis), Differential Equations (First-order differential equations, Second-order linear differential equations, Applications in physics and engineering), Discrete Mathematics (Set theory, Logic, Graph theory, Combinatorics).""",
        
        'physics': """Physics: Mechanics (Kinematics - motion in one and two dimensions, Newton's laws of motion, Work and energy, Conservation of momentum, Rotational motion, Gravitation), Thermodynamics (Laws of thermodynamics, Heat engines, Entropy, Kinetic theory of gases), Electromagnetism (Electric fields and potentials, Gauss's law, Magnetic fields, Electromagnetic induction, Faraday's law, Lenz's law, AC and DC circuits), Optics (Reflection and refraction, Interference and diffraction, Polarization, Optical instruments), Modern Physics (Quantum mechanics basics, Photoelectric effect, Atomic structure, Nuclear physics, Special relativity), Wave Motion (Simple harmonic motion, Wave properties, Sound waves, Doppler effect)."""
    }
    
    return syllabi.get(template_name, "General academic content covering fundamental concepts and applications.")

@app.route('/api/upload', methods=['POST'])
def upload_file():
    """API endpoint to handle file uploads"""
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
                with open(temp_path, 'r', encoding='utf-8', errors='ignore') as f:
                    text_content = f.read()
            
            # Clean up temp file
            os.remove(temp_path)
            
            if not text_content.strip():
                return jsonify({'success': False, 'error': 'No text content found in file'}), 400
            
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
            'error': f'File upload error: {str(e)}'
        }), 500

if __name__ == '__main__':
    print("🚀 AI Question Generator Backend")
    print("=" * 50)
    
    # Check API key configuration
    if not GROQ_API_KEY:
        print("⚠️  WARNING: GROQ_API_KEY not found in environment!")
        print("   Please add your API key to the .env file:")
        print("   GROQ_API_KEY=your_api_key_here")
        print("   Running in fallback mode...")
    else:
        print(f"✅ API key configured: {GROQ_API_KEY[:10]}...")
    
    # Check generator availability
    try:
        from final_generator import generate_questions
        print("✅ Question generator available")
    except ImportError:
        print("⚠️  Question generator not found, using direct API calls")
    
    # Check required libraries
    missing_libs = []
    try:
        import groq
        print("✅ Groq library available")
    except ImportError:
        missing_libs.append("groq")
    
    try:
        import pdfplumber
        print("✅ PDF processing available")
    except ImportError:
        missing_libs.append("pdfplumber")
    
    if missing_libs:
        print(f"⚠️  Missing libraries: {', '.join(missing_libs)}")
        print(f"   Install with: pip install {' '.join(missing_libs)}")
    
    print("\n🌐 Server URLs:")
    print("   Frontend: http://localhost:5000")
    print("   API Status: http://localhost:5000/api/status")
    print("   API Generate: http://localhost:5000/api/generate")
    print("\n🔧 Starting Flask server...")
    
    app.run(debug=True, host='0.0.0.0', port=5000)