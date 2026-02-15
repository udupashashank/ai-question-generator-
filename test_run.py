#!/usr/bin/env python3
"""
Test Flask app startup directly with debugging.
"""

import sys
import os
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

print("[DEBUG] Importing app...", flush=True)
from app import app
print("[DEBUG] App imported successfully", flush=True)

if __name__ == '__main__':
    print("\n[DEBUG] About to start Flask server on port 8888", flush=True)
    
    try:
        print("[DEBUG] Creating Flask WSGI container...", flush=True)
        
        # Run Flask directly with threading
        print("[DEBUG] Calling app.run()...", flush=True)
        app.run(
            host='0.0.0.0',
            port=8888,
            debug=False,
            use_reloader=False,
            threaded=True
        )
        print("[DEBUG] app.run() returned (should not reach here)", flush=True)
        
    except KeyboardInterrupt:
        print("\n[INFO] Server stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"[ERROR] Failed to start server: {e}", flush=True)
        import traceback
        traceback.print_exc()
        sys.exit(1)
