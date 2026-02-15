#!/usr/bin/env python3
"""
Simple server starter - no emojis, just works
"""

import os
import sys
import subprocess
import webbrowser
import time
from threading import Timer

def start_server():
    print("AI Question Generator - Starting Server")
    print("=" * 50)
    
    # Change to script directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    print(f"Working directory: {script_dir}")
    
    # Check for server files
    server_files = ['app.py', 'server.py']
    server_file = None
    
    for file in server_files:
        if os.path.exists(file):
            server_file = file
            print(f"Found server file: {file}")
            break
    
    if not server_file:
        print("ERROR: No server file found!")
        print("Please ensure app.py or server.py exists")
        input("Press Enter to exit...")
        return
    
    # Open browser after 3 seconds
    Timer(3.0, lambda: webbrowser.open('http://localhost:5000')).start()
    
    print("\nStarting server...")
    print("Server URL: http://localhost:5000")
    print("Press Ctrl+C to stop")
    print("-" * 50)
    
    try:
        # Import and run the server
        if server_file == 'app.py':
            from app import app
        else:
            from server import app
        
        app.run(debug=False, host='0.0.0.0', port=5000)
        
    except KeyboardInterrupt:
        print("\nServer stopped by user")
    except Exception as e:
        print(f"Error: {e}")
        input("Press Enter to exit...")

if __name__ == '__main__':
    start_server()