#!/usr/bin/env python3
"""
Enhanced server starter - handles all path issues
"""

import os
import sys
import subprocess
import time
import webbrowser
from threading import Timer

def find_app_file():
    """Find the main app.py file"""
    possible_locations = [
        'app.py',
        '../app.py',
        './app.py',
        'server.py',
        '../server.py'
    ]
    
    for location in possible_locations:
        if os.path.exists(location):
            return location
    return None

def start_server():
    """Start the server using subprocess to avoid path issues"""
    
    print("🚀 AI Question Generator - Enhanced Startup")
    print("=" * 50)
    
    # Find the app file
    app_file = find_app_file()
    if not app_file:
        print("❌ Could not find app.py or server.py")
        return False
    
    print(f"📁 Found server file: {app_file}")
    
    # Start the server using subprocess
    try:
        print("🚀 Starting backend server...")
        
        # Use subprocess to start the server
        process = subprocess.Popen([
            sys.executable, app_file
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        
        # Wait a moment for server to start
        time.sleep(3)
        
        # Check if process is still running
        if process.poll() is None:
            print("✅ Server started successfully!")
            print("🌐 Server running at: http://localhost:5000")
            print("🔧 API Status: http://localhost:5000/api/status")
            print("📤 Upload endpoint: http://localhost:5000/api/upload")
            
            # Open browser
            Timer(2.0, lambda: webbrowser.open('http://localhost:5000')).start()
            
            # Wait for process to complete
            try:
                process.wait()
            except KeyboardInterrupt:
                print("\n👋 Server stopped by user")
                process.terminate()
            
            return True
        else:
            stdout, stderr = process.communicate()
            print(f"❌ Server failed to start")
            print(f"Error: {stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        return False

if __name__ == '__main__':
    success = start_server()
    if not success:
        print("\n💡 Alternative: Try running 'python app.py' manually")
        input("Press Enter to exit...")