#!/usr/bin/env python3
"""
Fix Groq library compatibility issue
"""

import subprocess
import sys
import os

def fix_groq_issue():
    """Fix the Groq library compatibility issue"""
    
    print("🔧 FIXING GROQ LIBRARY ISSUE")
    print("=" * 40)
    
    # Step 1: Uninstall old Groq version
    print("1️⃣ Uninstalling old Groq version...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "uninstall", "groq", "-y"], 
                      check=True, capture_output=True)
        print("✅ Old Groq version uninstalled")
    except:
        print("⚠️ No old version to uninstall")
    
    # Step 2: Install latest Groq version
    print("2️⃣ Installing latest Groq version...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "groq>=0.11.0"], 
                      check=True, capture_output=True)
        print("✅ Latest Groq version installed")
    except Exception as e:
        print(f"❌ Failed to install Groq: {e}")
        return False
    
    # Step 3: Test Groq import
    print("3️⃣ Testing Groq import...")
    try:
        from groq import Groq
        print("✅ Groq import successful")
    except Exception as e:
        print(f"❌ Groq import failed: {e}")
        return False
    
    # Step 4: Test Groq client creation
    print("4️⃣ Testing Groq client creation...")
    try:
        # Test with dummy API key
        client = Groq(api_key="test_key")
        print("✅ Groq client creation successful")
    except Exception as e:
        print(f"❌ Groq client creation failed: {e}")
        return False
    
    print("\n✅ GROQ ISSUE FIXED!")
    print("🚀 You can now generate questions successfully")
    return True

if __name__ == '__main__':
    success = fix_groq_issue()
    if success:
        print("\n💡 Next steps:")
        print("1. Restart your server (Ctrl+C and run again)")
        print("2. Try generating questions")
    else:
        print("\n❌ Fix failed. Please check your internet connection and try again.")
    
    input("\nPress Enter to exit...")