#!/usr/bin/env python3
"""
Flask Backend for AI Question Generator Web Interface
Securely handles API keys and integrates with existing generators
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
import logging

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

def generate_questions_with_backend(context_text, num_questions, difficulty_level, question_types, sample_content):
    """Generate questions using your existing generator"""
    
    try:
        # Import your existing generator
        from final_generator import generate_questions
        
        # Check if API key is available
        if not GROQ_API_KEY:
            raise Exception("API key not configured on server. Please contact administrator.")
        
        # Convert question_types list to string format that your function expects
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
        # Fallback if final_generator is not available
        return generate_fallback_questions(context_text, num_questions, difficulty_level, question_types, sample_content)
    except Exception as e:
        error_str = str(e).lower()
        if "authentication" in error_str or "401" in error_str:
            raise Exception("Invalid API key configuration. Please contact administrator.")
        elif "rate limit" in error_str or "429" in error_str:
            raise Exception("Rate limit exceeded. Please wait a few minutes and try again.")
        elif "network" in error_str or "connection" in error_str:
            raise Exception("Network connection error. Please check server internet connection.")
        elif "timeout" in error_str:
            raise Exception("Request timeout. Please try again with shorter content.")
        else:
            raise Exception(f"Error generating questions: {str(e)}")

def generate_fallback_questions(context_text, num_questions, difficulty_level, question_types, sample_content):
    """Fallback question generator when main generator is not available"""
    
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
    
    questions = f"""AI GENERATED EXAM QUESTIONS (FALLBACK MODE)
================================================

Configuration:
- Number of Questions: {num_questions}
- Difficulty: {difficulty_map.get(difficulty_level, 'Mixed difficulty')}
- Types: {selected_types}
- Syllabus Content: {len(context_text)} characters
- Sample Content: {len(sample_content)} characters

NOTE: This is a fallback mode. For AI-generated questions, please ensure the backend is properly configured with API keys.

"""

    for i in range(1, int(num_questions) + 1):
        if 'mcq' in question_types and i <= int(num_questions) // 2 + 1:
            questions += f"""Question {i}: [Multiple Choice - 2 marks]
Based on the syllabus content, which of the following statements is most accurate?

A) First concept from the syllabus
B) Second concept from the syllabus (Correct Answer)
C) Third concept from the syllabus
D) Fourth concept from the syllabus

Answer: B
Explanation: This question tests understanding of key concepts from the provided syllabus content.

"""
        elif 'short' in question_types:
            questions += f"""Question {i}: [Short Answer - 5-7 marks]
Explain the main concepts covered in the syllabus content. Provide specific examples and demonstrate your understanding.

Expected Answer Approach:
- Define key terms and concepts
- Provide relevant examples from the syllabus
- Explain relationships between different concepts
- Demonstrate practical understanding

"""
        elif 'long' in question_types:
            questions += f"""Question {i}: [Long Answer - 10-15 marks]
Critically analyze and evaluate the concepts presented in the syllabus. Discuss their theoretical foundations, practical applications, and broader implications.

Expected Answer Approach:
- Comprehensive analysis of theoretical concepts
- Critical evaluation with supporting evidence
- Discussion of practical applications and real-world examples
- Analysis of implications and future developments
- Well-structured conclusion with personal insights

"""

    questions += f"""
--- End of Questions ---
Generated using AI Question Generator (Fallback Mode)
Timestamp: {json.dumps({"timestamp": "server-generated"})}
"""
    
    return questions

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
        # Check if API key is configured
        api_key_status = "configured" if GROQ_API_KEY else "missing"
        
        # Check if generator is available
        try:
            from final_generator import generate_questions
            generator_status = "available"
        except ImportError:
            generator_status = "fallback"
        
        return jsonify({
            'status': 'online',
            'api_key': api_key_status,
            'generator': generator_status,
            'message': 'Backend is running'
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
        # Get form data
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Extract parameters
        num_questions = int(data.get('numQuestions', 5))
        difficulty = data.get('difficulty', 'mixed')
        question_types = data.get('questionTypes', ['mcq'])
        syllabus_content = data.get('syllabusContent', '').strip()
        sample_content = data.get('sampleContent', '').strip()
        
        # Validation
        if not syllabus_content:
            return jsonify({'error': 'Syllabus content is required'}), 400
        
        if not question_types:
            return jsonify({'error': 'At least one question type must be selected'}), 400
        
        if num_questions < 1 or num_questions > 20:
            return jsonify({'error': 'Number of questions must be between 1 and 20'}), 400
        
        # Generate questions
        questions = generate_questions_with_backend(
            syllabus_content,
            num_questions,
            difficulty,
            question_types,
            sample_content
        )
        
        return jsonify({
            'success': True,
            'questions': questions,
            'metadata': {
                'num_questions': num_questions,
                'difficulty': difficulty,
                'question_types': question_types,
                'syllabus_length': len(syllabus_content),
                'has_sample': bool(sample_content),
                'api_key_configured': bool(GROQ_API_KEY)
            }
        })
        
    except Exception as e:
        print(f"Error in generate_questions: {str(e)}")
        print(traceback.format_exc())
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


def summarize_textbook(text, max_chars=3000):
    """Create a simple syllabus-like copy from a textbook text.

    This is a lightweight heuristic summarizer: prefer lines containing
    'Chapter'/'Module'/'Contents' headings, else return the first chunk.
    """
    if not text:
        return ''

    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    headings = [ln for ln in lines if any(k in ln.lower() for k in ['chapter', 'module', 'contents', 'unit', 'syllabus'])]

    if headings:
        # collect a few headings and context
        out = []
        for i, h in enumerate(headings[:20]):
            out.append(h)
            # append a couple of following lines as brief context
            try:
                idx = lines.index(h)
                snippet = ' '.join(lines[idx+1:idx+3])
                if snippet:
                    out.append(snippet)
            except ValueError:
                pass

        result = '\n'.join(out)
        return result[:max_chars]

    # fallback: return the first max_chars characters with simple chunking into modules
    snippet = text.strip()[:max_chars]
    # try to split into pseudo-modules by sentences
    return snippet


@app.route('/api/generate_textbook', methods=['POST'])
def generate_from_textbook():
    """API endpoint: accept textbook content, produce syllabus copy and a model question paper."""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'success': False, 'error': 'No data provided'}), 400

        textbook_content = data.get('textbookContent', '').strip()
        num_questions = int(data.get('numQuestions', 10))
        difficulty = data.get('difficulty', 'mixed')
        question_types = data.get('questionTypes', ['mcq'])

        if not textbook_content:
            return jsonify({'success': False, 'error': 'Textbook content is required'}), 400

        # Build a syllabus-like copy
        syllabus_copy = summarize_textbook(textbook_content)

        # Generate model question paper using the syllabus copy
        try:
            model_questions = generate_questions_with_backend(
                syllabus_copy,
                num_questions,
                difficulty,
                question_types,
                sample_content=''
            )
        except Exception as e:
            # If generation fails, return syllabus copy and an informative message
            return jsonify({
                'success': False,
                'error': str(e),
                'syllabusCopy': syllabus_copy
            }), 500

        return jsonify({
            'success': True,
            'syllabusCopy': syllabus_copy,
            'modelQuestionPaper': model_questions
        })

    except Exception as e:
        print(f"Error in generate_from_textbook: {str(e)}")
        print(traceback.format_exc())
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/upload', methods=['POST', 'OPTIONS'])
def upload_file():
    """API endpoint to handle file uploads"""
    print(f"Upload request received - Method: {request.method}")
    logging.info("Upload from %s - Method: %s", request.remote_addr, request.method)
    # Log a subset of headers for debugging CORS/preflight issues
    try:
        hdrs = {k: v for k, v in request.headers.items()}
        logging.debug("Upload headers: %s", hdrs)
    except Exception:
        logging.debug("Could not enumerate request headers")

    # Handle CORS preflight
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
        file_type = request.form.get('type', 'syllabus')  # 'syllabus' or 'sample'
        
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


@app.after_request
def add_cors_headers(response):
    """Ensure all responses include permissive CORS headers for the frontend."""
    response.headers.setdefault('Access-Control-Allow-Origin', '*')
    response.headers.setdefault('Access-Control-Allow-Headers', 'Content-Type,Authorization,X-Requested-With,Accept,Origin')
    response.headers.setdefault('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response


@app.route('/api/debug', methods=['GET', 'POST', 'OPTIONS'])
def debug_endpoint():
    """Simple debug endpoint that echoes request details for diagnostics.

    Use this to verify whether OPTIONS/POST preflight requests reach the backend
    and to inspect headers sent by the browser.
    """
    info = {
        'method': request.method,
        'remote_addr': request.remote_addr,
        'args': request.args.to_dict(),
        'form': request.form.to_dict(),
        'headers': {k: v for k, v in request.headers.items()}
    }

    try:
        info['json'] = request.get_json(silent=True)
    except Exception:
        info['json'] = None

    logging.info("Debug endpoint hit: %s", info)
    return jsonify({'success': True, 'debug': info})


@app.route('/test-upload', methods=['GET'])
def test_upload_page():
        """Serve a tiny HTML page (same origin) to test file uploads to /api/upload.

        Use this to reproduce uploads from the browser without cross-origin issues.
        """
        html = '''
        <!doctype html>
        <html>
        <head><meta charset="utf-8"><title>Upload Test</title></head>
        <body>
            <h3>Upload Test Page</h3>
            <p>Select a PDF or TXT file and press Upload.</p>
            <form id="uform">
                <input type="file" id="file" name="file" accept=".pdf,.txt" />
                <select id="type" name="type">
                    <option value="textbook">textbook</option>
                    <option value="syllabus">syllabus</option>
                    <option value="sample">sample</option>
                </select>
                <button type="button" id="uploadBtn">Upload</button>
            </form>
            <pre id="result" style="white-space:pre-wrap;border:1px solid #ccc;padding:8px;margin-top:10px;max-height:400px;overflow:auto;"></pre>

            <script>
                document.getElementById('uploadBtn').addEventListener('click', async function(){
                    const fileInput = document.getElementById('file');
                    if (!fileInput.files || fileInput.files.length === 0) {
                        alert('Please choose a file first');
                        return;
                    }
                    const fd = new FormData();
                    fd.append('file', fileInput.files[0]);
                    fd.append('type', document.getElementById('type').value);

                    const resEl = document.getElementById('result');
                    resEl.textContent = 'Uploading...';

                    try {
                        const resp = await fetch('/api/upload', { method: 'POST', body: fd });
                        const j = await resp.json();
                        resEl.textContent = JSON.stringify({status: resp.status, ok: resp.ok, body: j}, null, 2);
                    } catch (err) {
                        resEl.textContent = 'Error: ' + err.toString();
                    }
                });
            </script>
        </body>
        </html>
        '''
        return html

if __name__ == '__main__':
    # Check if API key is configured
    if not GROQ_API_KEY:
        print("WARNING: GROQ_API_KEY not found in environment variables!")
        print("Please add your API key to the .env file:")
        print("GROQ_API_KEY=your_api_key_here")
        print("\nRunning in fallback mode...")
    else:
        print("✓ API key configured")
    
    # Check if generator is available
    try:
        from final_generator import generate_questions
        print("✓ Question generator available")
    except ImportError:
        print("⚠ Question generator not found, using fallback mode")
    
    # Configure basic logging to console
    logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')
    logging.info("\n🚀 Starting Flask server...")
    logging.info("📱 Frontend: http://localhost:5000")
    logging.info("🔧 API Status: http://localhost:5000/api/status")

    # Bind to 0.0.0.0 (all interfaces) instead of loopback, as loopback binding
    # sometimes fails silently on Windows. The server will listen on port 5000
    # and be accessible via 127.0.0.1:5000, localhost:5000, and the machine IP.
    app.run(debug=False, host='0.0.0.0', port=5000, use_reloader=False)