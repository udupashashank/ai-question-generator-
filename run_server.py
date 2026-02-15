#!/usr/bin/env python3
"""
Run Flask app directly with threading support.
"""

import sys
import os
from pathlib import Path
import threading

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from app import app

if __name__ == '__main__':
    print("\n🚀 Starting Flask server directly on http://127.0.0.1:8888")
    print("📱 Frontend: http://127.0.0.1:8888")
    print("🔧 API Status: http://127.0.0.1:8888/api/status")
    print("📤 Test upload: http://127.0.0.1:8888/test-upload")
    print("\nPress CTRL+C to stop.\n")
    
    try:
        # Run Flask directly with threading
        app.run(
            host='0.0.0.0',
            port=8888,
            debug=False,
            use_reloader=False,
            threaded=True
        )
    except Exception as e:
        print(f"[ERROR] Failed to start server: {e}")
        import traceback
        traceback.print_exc()

