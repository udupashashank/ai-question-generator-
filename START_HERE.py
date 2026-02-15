#!/usr/bin/env python3
"""
Simple server starter - just double-click this file!
"""

import os
import sys
import webbrowser
import time
from threading import Timer

def open_browser():
    """Open browser after a short delay"""
    time.sleep(2)
    webbrowser.open('http://localhost:5000')

if __name__ == '__main__':
    print("🚀 AI Question Generator")
    print("=" * 50)
    
    # Set working directory to script location
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    print(f"📁 Working directory: {os.getcwd()}")
    
    # Check if required files exist
    if not os.path.exists('app.py'):
        print("❌ app.py not found!")
        input("Press Enter to exit...")
        sys.exit(1)
    
    # Start browser in background
    Timer(3.0, open_browser).start()
    
    print("\n🌐 Server will start at: http://localhost:5000")
    print("🌐 Browser will open automatically in 3 seconds")
    print("🛑 Press Ctrl+C to stop the server")
    print("\n" + "=" * 50)
    
    try:
        # Import and start the app
        from app import app
        app.run(debug=False, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n👋 Server stopped by user")
    except Exception as e:
        print(f"❌ Error: {e}")
        input("Press Enter to exit...")