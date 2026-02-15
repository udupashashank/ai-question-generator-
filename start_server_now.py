#!/usr/bin/env python3
"""
Start the optimized backend server immediately
"""

import sys
import os
import webbrowser
from threading import Timer

# Add backend directory to Python path
sys.path.insert(0, os.path.join(os.getcwd(), 'backend'))

def open_browser():
    """Open browser after server starts"""
    webbrowser.open('http://localhost:5001')

def start_backend():
    print("🚀 AI Question Generator - Optimized Backend")
    print("=" * 50)
    
    # Change to backend directory
    backend_dir = os.path.join(os.getcwd(), 'backend')
    if os.path.exists(backend_dir):
        os.chdir(backend_dir)
        print(f"✅ Changed to backend directory: {backend_dir}")
    
    # Open browser after 3 seconds
    Timer(3.0, open_browser).start()
    
    try:
        # Import and run the backend app
        from app import app
        print("✅ Backend app imported successfully")
        print("\n🌐 Server starting at: http://localhost:5001")
        print("🔧 API Status: http://localhost:5001/api/status")
        print("📤 Upload Test: http://localhost:5001/api/upload")
        print("🛑 Press Ctrl+C to stop\n")
        
        # Start the server
        app.run(debug=False, host='0.0.0.0', port=5001)
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Trying alternative import...")
        
        # Try importing from current directory
        sys.path.insert(0, os.getcwd())
        try:
            import backend.app as backend_app
            backend_app.app.run(debug=False, host='0.0.0.0', port=5001)
        except Exception as e2:
            print(f"❌ Failed to start backend: {e2}")
            
    except KeyboardInterrupt:
        print("\n👋 Server stopped by user")
    except Exception as e:
        print(f"❌ Error starting server: {e}")

if __name__ == '__main__':
    start_backend()