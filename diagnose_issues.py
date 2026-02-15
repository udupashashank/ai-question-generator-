#!/usr/bin/env python3
"""
Diagnose all current issues
"""

import requests
import os
import sys

def diagnose_all():
    """Diagnose all potential issues"""
    
    print("🔍 DIAGNOSING ALL ISSUES")
    print("=" * 40)
    
    issues = []
    
    # Check 1: Groq library
    print("1️⃣ Checking Groq library...")
    try:
        from groq import Groq
        # Test client creation
        client = Groq(api_key="test")
        print("✅ Groq library working")
    except Exception as e:
        print(f"❌ Groq issue: {e}")
        issues.append("Groq library compatibility")
    
    # Check 2: Backend connection
    print("2️⃣ Checking backend connection...")
    backend_running = False
    for port in [5000, 5001]:
        try:
            response = requests.get(f'http://localhost:{port}/api/status', timeout=2)
            if response.status_code == 200:
                print(f"✅ Backend running on port {port}")
                backend_running = True
                backend_port = port
                break
        except:
            continue
    
    if not backend_running:
        print("❌ Backend not running")
        issues.append("Backend not started")
        return issues
    
    # Check 3: Upload endpoint
    print("3️⃣ Checking upload endpoint...")
    try:
        files = {'file': ('test.txt', 'test content', 'text/plain')}
        data = {'type': 'syllabus'}
        response = requests.post(f'http://localhost:{backend_port}/api/upload', 
                               files=files, data=data, timeout=5)
        
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                print("✅ Upload endpoint working")
            else:
                print(f"❌ Upload error: {result.get('error')}")
                issues.append("Upload endpoint error")
        else:
            print(f"❌ Upload HTTP {response.status_code}")
            issues.append("Upload HTTP error")
    except Exception as e:
        print(f"❌ Upload test failed: {e}")
        issues.append("Upload connection failed")
    
    # Check 4: API key
    print("4️⃣ Checking API key...")
    api_key = os.getenv('GROQ_API_KEY')
    if api_key:
        print("✅ API key configured")
    else:
        print("⚠️ API key missing (fallback mode)")
    
    # Check 5: Frontend configuration
    print("5️⃣ Checking frontend configuration...")
    try:
        with open('frontend/script.js', 'r') as f:
            content = f.read()
        
        if f'localhost:{backend_port}' in content:
            print(f"✅ Frontend configured for port {backend_port}")
        else:
            print(f"❌ Frontend port mismatch")
            issues.append("Frontend port configuration")
    except:
        print("❌ Cannot read frontend config")
        issues.append("Frontend file access")
    
    return issues

if __name__ == '__main__':
    issues = diagnose_all()
    
    print("\n" + "=" * 40)
    if not issues:
        print("🎉 NO ISSUES FOUND!")
        print("Everything should be working correctly.")
    else:
        print(f"❌ FOUND {len(issues)} ISSUE(S):")
        for i, issue in enumerate(issues, 1):
            print(f"   {i}. {issue}")
        
        print(f"\n💡 SOLUTIONS:")
        if "Groq library compatibility" in issues:
            print("   • Run: python fix_groq_error.py")
        if "Backend not started" in issues:
            print("   • Run: python CONNECT_BACKEND.bat")
        if "Upload" in str(issues):
            print("   • Restart backend server")
        if "Frontend port configuration" in issues:
            print("   • Check frontend/script.js API_BASE_URL")
    
    input("\nPress Enter to exit...")