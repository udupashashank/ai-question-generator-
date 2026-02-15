#!/usr/bin/env python3
"""
Simple startup script for the AI Question Generator
"""

import os
import sys
import subprocess
from pathlib import Path

def check_requirements():
    """Check if required packages are installed"""
    try:
        import flask
        import flask_cors
        import dotenv
        import pdfplumber
        import groq
        print("✓ All required packages are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing package: {e}")
        print("\nTo install requirements, run:")
        print("pip install -r requirements.txt")
        return False

def check_env_file():
    """Check if .env file exists and has API key"""
    env_file = Path('.env')
    if not env_file.exists():
        print("❌ .env file not found")
        print("\nPlease create a .env file with your Groq API key:")
        print("GROQ_API_KEY=your_api_key_here")
        return False
    
    # Read .env file
    with open('.env', 'r') as f:
        content = f.read()
    
    if 'GROQ_API_KEY=' not in content or content.strip().endswith('GROQ_API_KEY='):
        print("❌ GROQ_API_KEY not configured in .env file")
        print("\nPlease add your Groq API key to the .env file:")
        print("GROQ_API_KEY=your_api_key_here")
        return False
    
    print("✓ API key configured in .env file")
    return True

def check_generator():
    """Check if the question generator is available"""
    try:
        from final_generator import generate_questions_with_groq
        print("✓ Question generator (final_generator.py) is available")
        return True
    except ImportError:
        print("⚠ Question generator not found - will use fallback mode")
        print("  To use AI generation, ensure final_generator.py is in the same directory")
        return False

def main():
    """Main startup function"""
    print("🧠 AI Question Generator - Startup Check")
    print("=" * 50)
    
    # Check all requirements
    requirements_ok = check_requirements()
    env_ok = check_env_file()
    generator_available = check_generator()
    
    print("\n" + "=" * 50)
    
    if not requirements_ok:
        print("❌ Cannot start - missing required packages")
        sys.exit(1)
    
    if not env_ok:
        print("❌ Cannot start - API key not configured")
        sys.exit(1)
    
    print("🚀 Starting the application...")
    print("\n📱 Open your browser and go to: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop the server")
    print("\n" + "=" * 50)
    
    # Start the Flask app
    try:
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped by user")
    except Exception as e:
        print(f"\n❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()