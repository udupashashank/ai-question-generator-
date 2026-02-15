#!/usr/bin/env python3
"""
Check if backend is running
"""

import requests
import json

def check_backend():
    """Check if backend server is running and responding"""
    
    ports_to_check = [5000, 5001]
    
    for port in ports_to_check:
        print(f"\n🔍 Checking port {port}...")
        
        try:
            # Check status endpoint
            response = requests.get(f'http://localhost:{port}/api/status', timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Backend CONNECTED on port {port}")
                print(f"   Status: {data.get('status', 'unknown')}")
                print(f"   API Key: {data.get('api_key', 'unknown')}")
                print(f"   Generator: {data.get('generator', 'unknown')}")
                print(f"   Version: {data.get('version', 'unknown')}")
                
                # Test upload endpoint
                try:
                    upload_response = requests.options(f'http://localhost:{port}/api/upload', timeout=5)
                    print(f"   Upload endpoint: ✅ Available (HTTP {upload_response.status_code})")
                except:
                    print(f"   Upload endpoint: ❌ Not responding")
                
                return port
            else:
                print(f"❌ Server responded with HTTP {response.status_code}")
                
        except requests.exceptions.ConnectionError:
            print(f"❌ No server running on port {port}")
        except requests.exceptions.Timeout:
            print(f"⏱️ Timeout connecting to port {port}")
        except Exception as e:
            print(f"❌ Error checking port {port}: {e}")
    
    print(f"\n❌ NO BACKEND FOUND on any port")
    return None

def check_frontend_config():
    """Check frontend configuration"""
    print(f"\n🔍 Checking frontend configuration...")
    
    try:
        with open('frontend/script.js', 'r') as f:
            content = f.read()
            
        if 'localhost:5000' in content:
            print("✅ Frontend configured for port 5000")
        elif 'localhost:5001' in content:
            print("⚠️ Frontend configured for port 5001")
        else:
            print("❓ Frontend port configuration unclear")
            
    except Exception as e:
        print(f"❌ Error checking frontend config: {e}")

if __name__ == '__main__':
    print("🔍 BACKEND CONNECTION CHECK")
    print("=" * 40)
    
    running_port = check_backend()
    check_frontend_config()
    
    print(f"\n" + "=" * 40)
    if running_port:
        print(f"✅ RESULT: Backend is CONNECTED on port {running_port}")
        print(f"🌐 Frontend URL: http://localhost:{running_port}")
        print(f"🔧 API Status: http://localhost:{running_port}/api/status")
        print(f"📤 Upload URL: http://localhost:{running_port}/api/upload")
    else:
        print(f"❌ RESULT: Backend is NOT CONNECTED")
        print(f"💡 Solution: Run 'python START_HERE.py' to start the server")
    
    input("\nPress Enter to exit...")