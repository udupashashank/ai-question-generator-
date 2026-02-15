#!/usr/bin/env python3
"""Minimal standalone Flask server for testing."""
import sys
import os

# Add current dir to path
sys.path.insert(0, os.path.dirname(__file__))

from flask import Flask

# Create a minimal test app
test_app = Flask(__name__)

@test_app.route('/health')
def health():
    return {'status': 'ok'}

if __name__ == '__main__':
    print("[DEBUG] Starting minimal Flask app...")
    try:
        test_app.run(host='127.0.0.1', port=9999, debug=False, use_reloader=False, threaded=True)
    except OSError as e:
        print(f"[ERROR] OSError: {e}")
        import traceback
        traceback.print_exc()
    except Exception as e:
        print(f"[ERROR] Exception: {e}")
        import traceback
        traceback.print_exc()
    print("[DEBUG] Flask exited (should not reach here)")
