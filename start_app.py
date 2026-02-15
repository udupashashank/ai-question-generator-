#!/usr/bin/env python3
"""
Startup Script for AI Question Generator
Checks dependencies and starts the application
"""

import os
import sys
import subprocess
import importlib.util

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def check_and_install_requirements():
    """Check and install required packages"""
    required_packages = {
        'flask': 'Flask',
        'flask_cors': 'Flask-CORS', 
        'groq': 'groq',
        'pdfplumber': 'pdfplumber',
        'python-dotenv': 'python-dotenv',
        'werkzeug': 'Werkzeug'
    }
    
    missing_packages = []
    
    print("🔍 Checking required packages...")
    
    for package, pip_name in required_packages.items():
        try:
            if package == 'flask_cors':
                import flask_cors
            elif package == 'python-dotenv':
                import dotenv
            else:
                __import__(package)
            print(f"✅ {pip_name} is installed")
        except ImportError:
            print(f"❌ {pip_name} is missing")
            missing_packages.append(pip_name)
    
    if missing_packages:
        print(f"\n📦 Installing missing packages: {', '.join(missing_packages)}")
        try:
            subprocess.check_call([
                sys.executable, '-m', 'pip', 'install'
            ] + missing_packages)
            print("✅ All packages installed successfully!")
            return True
        except subprocess.CalledProcessError:
            print("❌ Failed to install packages. Please install manually:")
            print(f"   pip install {' '.join(missing_packages)}")
            return False
    
    return True

def check_env_file():
    """Check if .env file exists and has API key"""
    if not os.path.exists('.env'):
        print("⚠️  .env file not found!")
        print("   Creating .env file template...")
        
        with open('.env', 'w') as f:
            f.write("# AI Question Generator Configuration\n")
            f.write("# Get your API key from: https://console.groq.com/\n")
            f.write("GROQ_API_KEY=your_api_key_here\n")
        
        print("✅ Created .env file template")
        print("   Please add your GROQ API key to the .env file")
        return False
    
    # Check if API key is configured
    with open('.env', 'r') as f:
        content = f.read()
        if 'GROQ_API_KEY=your_api_key_here' in content or 'GROQ_API_KEY=' in content and len(content.split('GROQ_API_KEY=')[1].split('\n')[0].strip()) < 10:
            print("⚠️  API key not configured in .env file")
            print("   Please add your GROQ API key to the .env file")
            print("   Get your key from: https://console.groq.com/")
            return False
    
    print("✅ .env file configured")
    return True

def check_source_documents():
    """Check if source documents directory exists"""
    if not os.path.exists('source_documents'):
        print("📁 Creating source_documents directory...")
        os.makedirs('source_documents')
        print("✅ Created source_documents directory")
        print("   You can add PDF/TXT files here for processing")
    else:
        files = [f for f in os.listdir('source_documents') if f.endswith(('.pdf', '.txt'))]
        print(f"✅ Found {len(files)} document(s) in source_documents/")
    
    return True

def check_required_files():
    """Check if all required files exist"""
    required_files = [
        'index.html',
        'script.js', 
        'style.css',
        'server.py'
    ]
    
    missing_files = []
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file} found")
        else:
            print(f"❌ {file} missing")
            missing_files.append(file)
    
    if missing_files:
        print(f"\n❌ Missing required files: {', '.join(missing_files)}")
        return False
    
    return True

def start_server():
    """Start the Flask server"""
    print("\n🚀 Starting AI Question Generator...")
    print("=" * 60)
    print("📱 Frontend: http://localhost:5000")
    print("🔧 API Status: http://localhost:5000/api/status") 
    print("📋 API Generate: http://localhost:5000/api/generate")
    print("=" * 60)
    print("\n💡 Usage Tips:")
    print("   1. Open http://localhost:5000 in your browser")
    print("   2. Add syllabus content (text or upload PDF)")
    print("   3. Select question types and difficulty")
    print("   4. Click 'Generate Questions'")
    print("   5. Copy, download, or print your questions")
    print("\n🛑 Press Ctrl+C to stop the server")
    print("=" * 60)
    
    try:
        # Import and run the server
        from server import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped by user")
    except Exception as e:
        print(f"\n❌ Server error: {e}")
        print("   Check the error message above for details")

def main():
    """Main startup function"""
    print("🎓 AI Question Generator - Startup Check")
    print("=" * 50)
    
    # Run all checks
    checks = [
        ("Python Version", check_python_version),
        ("Required Packages", check_and_install_requirements),
        ("Environment File", check_env_file),
        ("Required Files", check_required_files),
        ("Source Documents", check_source_documents)
    ]
    
    all_passed = True
    for check_name, check_func in checks:
        print(f"\n🔍 {check_name}:")
        if not check_func():
            all_passed = False
    
    print("\n" + "=" * 50)
    
    if all_passed:
        print("✅ All checks passed! Starting server...")
        start_server()
    else:
        print("❌ Some checks failed. Please fix the issues above.")
        print("\n💡 Common solutions:")
        print("   • Install missing packages: pip install flask flask-cors groq pdfplumber python-dotenv")
        print("   • Add API key to .env file: GROQ_API_KEY=your_key_here")
        print("   • Get API key from: https://console.groq.com/")

if __name__ == "__main__":
    main()