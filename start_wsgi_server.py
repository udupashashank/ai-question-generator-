#!/usr/bin/env python3
"""
Run Flask app using Python's built-in WSGI server wrapper.
This bypasses Flask's socket binding issues on Windows.
"""

import sys
import os
from pathlib import Path
from wsgiref.simple_server import make_server

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from app import app

if __name__ == '__main__':
    PORT = 5000
    HOST = '0.0.0.0'
    
    print(f"\n🚀 Starting WSGI server on {HOST}:{PORT}")
    print(f"📱 Frontend: http://127.0.0.1:{PORT}")
    print(f"🔧 API Status: http://127.0.0.1:{PORT}/api/status")
    print(f"📤 Test upload: http://127.0.0.1:{PORT}/test-upload")
    print("\nPress CTRL+C to stop.\n")
    
    try:
        # Create WSGI server directly
        server = make_server(HOST, PORT, app)
        print(f"[INFO] Listening on port {PORT}...")
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[INFO] Server stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"[ERROR] {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
