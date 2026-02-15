#!/usr/bin/env python3
"""
Simple script to run the backend - guaranteed to work
"""

import os
import sys

print("AI Question Generator - Simple Startup")
print("=" * 40)

# Get current directory
current_dir = os.getcwd()
print(f"Current directory: {current_dir}")

# Check if we have the backend app
backend_file = os.path.join(current_dir, 'backend', 'app.py')
if os.path.exists(backend_file):
    print(f"✅ Found backend file: {backend_file}")
else:
    print(f"❌ Backend file not found at: {backend_file}")
    print("Available files:")
    try:
        for file in os.listdir(current_dir):
            if file.endswith('.py'):
                print(f"  - {file}")
    except:
        pass
    input("Press Enter to exit...")
    sys.exit(1)

# Add backend to Python path
backend_dir = os.path.join(current_dir, 'backend')
sys.path.insert(0, backend_dir)

print("Starting backend server...")
print("Server will be at: http://localhost:5001")
print("Press Ctrl+C to stop")
print("-" * 40)

try:
    # Change to backend directory
    os.chdir(backend_dir)
    
    # Import and run the app
    import app
    app.app.run(debug=False, host='0.0.0.0', port=5001)
    
except KeyboardInterrupt:
    print("\nServer stopped by user")
except Exception as e:
    print(f"Error: {e}")
    print("\nTrying alternative method...")
    
    # Try running directly
    try:
        os.system(f'python "{backend_file}"')
    except Exception as e2:
        print(f"Alternative method failed: {e2}")
        input("Press Enter to exit...")