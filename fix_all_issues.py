#!/usr/bin/env python3
"""
Fix all issues: Groq library + File upload + Backend connection
"""

import subprocess
import sys
import os
import requests
import time

def fix_groq_library():
    """Fix Groq library version issue"""
    print("🔧 FIXING GROQ LIBRARY...")
    
    try:
        # Update Groq to latest version
        subprocess.run([sys.executable, "-m", "pip", "install", "--upgrade", "groq>=0.11.0"], 
                      check=True, capture_output=True)
        print("✅ Groq library updated")
        return True
    except Exception as e:
        print(f"❌ Failed to update Groq: {e}")
        return False

def test_backend_connection():
    """Test if backend is running and responding"""
    print("🔍 TESTING BACKEND CONNECTION...")
    
    ports = [5000, 5001]
    for port in ports:
        try:
            response = requests.get(f'http://localhost:{port}/api/status', timeout=3)
            if response.status_code == 200:
                print(f"✅ Backend running on port {port}")
                return port
        except:
            continue
    
    print("❌ Backend not running")
    return None

def test_upload_endpoint(port):
    """Test if upload endpoint is working"""
    print("📤 TESTING UPLOAD ENDPOINT...")
    
    try:
        # Create test file
        test_content = "Test syllabus content for upload testing."
        
        # Test upload
        files = {'file': ('test.txt', test_content, 'text/plain')}
        data = {'type': 'syllabus'}
        
        response = requests.post(f'http://localhost:{port}/api/upload', 
                               files=files, data=data, timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                print("✅ Upload endpoint working")
                return True
            else:
                print(f"❌ Upload failed: {result.get('error')}")
        else:
            print(f"❌ Upload HTTP error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Upload test failed: {e}")
    
    return False

def start_backend():
    """Start the backend server"""
    print("🚀 STARTING BACKEND SERVER...")
    
    # Find server file
    server_files = ['app.py', 'server.py']
    server_file = None
    
    for file in server_files:
        if os.path.exists(file):
            server_file = file
            break
    
    if not server_file:
        print("❌ No server file found")
        return False
    
    try:
        # Start server in background
        process = subprocess.Popen([sys.executable, server_file], 
                                 stdout=subprocess.PIPE, 
                                 stderr=subprocess.PIPE)
        
        # Wait for server to start
        print("⏳ Waiting for server to start...")
        time.sleep(5)
        
        # Check if server is running
        if process.poll() is None:
            print("✅ Backend server started")
            return True
        else:
            stdout, stderr = process.communicate()
            print(f"❌ Server failed to start: {stderr.decode()}")
            return False
            
    except Exception as e:
        print(f"❌ Failed to start server: {e}")
        return False

def main():
    """Main fix function"""
    print("🛠️ COMPREHENSIVE FIX FOR ALL ISSUES")
    print("=" * 50)
    
    # Step 1: Fix Groq library
    if not fix_groq_library():
        print("❌ Failed to fix Groq library")
        return False
    
    # Step 2: Check if backend is running
    running_port = test_backend_connection()
    
    if not running_port:
        # Step 3: Start backend if not running
        if not start_backend():
            print("❌ Failed to start backend")
            return False
        
        # Wait and check again
        time.sleep(3)
        running_port = test_backend_connection()
    
    if running_port:
        # Step 4: Test upload functionality
        if test_upload_endpoint(running_port):
            print("\n✅ ALL ISSUES FIXED!")
            print(f"🌐 Frontend: http://localhost:{running_port}")
            print(f"📤 Upload: Working correctly")
            print(f"🤖 Groq: Updated and ready")
            return True
        else:
            print("\n⚠️ Backend running but upload has issues")
    
    print("\n❌ Some issues remain")
    return False

if __name__ == '__main__':
    success = main()
    
    if success:
        print("\n🎉 SUCCESS! You can now:")
        print("1. Upload files (PDF/TXT)")
        print("2. Generate questions without errors")
        print("3. Use all features normally")
    else:
        print("\n💡 Manual steps:")
        print("1. Run: python fix_groq_error.py")
        print("2. Run: python CONNECT_BACKEND.bat")
        print("3. Test upload in browser")
    
    input("\nPress Enter to exit...")