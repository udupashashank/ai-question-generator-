#!/usr/bin/env python3
"""
Run Flask app using Python's built-in http.server with WSGIRequestHandler.
This bypasses werkzeug's socket binding which seems to have Windows issues on this system.
"""

import sys
from pathlib import Path
from wsgiref.simple_server import make_server

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from app import app

if __name__ == '__main__':
    print("\n🚀 Starting Flask app with wsgiref HTTP server...")
    print("📱 Frontend: http://127.0.0.1:8000")
    print("🔧 API Status: http://127.0.0.1:8000/api/status")
    print("📤 Test upload: http://127.0.0.1:8000/test-upload")
    print("\nPress CTRL+C to stop.\n")
    
    try:
        # Create server using Python's built-in wsgiref
        # Try port 8000 since 5000 is blocked by Windows
        httpd = make_server('0.0.0.0', 8000, app)
        print("✓ Server created on http://127.0.0.1:8000")
        print("✓ Waiting for requests...")
        
        # Serve requests indefinitely
        httpd.serve_forever()
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
