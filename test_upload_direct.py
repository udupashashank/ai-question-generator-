#!/usr/bin/env python3
"""
Direct test of upload functionality
"""

import requests
import os

def test_upload():
    """Test the upload endpoint directly"""
    
    # Test if server is running
    try:
        response = requests.get('http://localhost:5000/api/status')
        print(f"✅ Server is running: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   Status: {data.get('status', 'unknown')}")
    except Exception as e:
        print(f"❌ Server not running: {e}")
        return False
    
    # Test upload endpoint
    try:
        # Create a simple test file
        test_content = "This is a test syllabus content for testing the upload functionality."
        test_file_path = "test_file.txt"
        
        with open(test_file_path, 'w') as f:
            f.write(test_content)
        
        # Test upload
        with open(test_file_path, 'rb') as f:
            files = {'file': ('test_file.txt', f, 'text/plain')}
            data = {'type': 'syllabus'}
            
            response = requests.post('http://localhost:5000/api/upload', files=files, data=data)
            
        # Clean up test file
        os.remove(test_file_path)
        
        print(f"📤 Upload test result: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                print("✅ Upload successful!")
                print(f"   Content length: {result.get('size', 0)}")
                print(f"   Filename: {result.get('filename', 'unknown')}")
                return True
            else:
                print(f"❌ Upload failed: {result.get('error', 'unknown error')}")
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            print(f"   Response: {response.text}")
            
    except Exception as e:
        print(f"❌ Upload test failed: {e}")
        
    return False

if __name__ == '__main__':
    print("🧪 Testing Upload Functionality")
    print("=" * 40)
    test_upload()