#!/usr/bin/env python3
"""Test environment variable loading"""

import os
import pathlib
from dotenv import load_dotenv

print("Testing .env file loading...")
print("="*60)

# Test 1: Load from backend/.env
backend_env = pathlib.Path('backend') / '.env'
print(f"\n1. Backend .env path: {backend_env}")
print(f"   Exists: {backend_env.exists()}")

if backend_env.exists():
    with open(backend_env, 'r') as f:
        content = f.read()
        print(f"   Content preview: {content[:100]}")
        if 'GROQ_API_KEY' in content:
            key_line = [line for line in content.split('\n') if 'GROQ_API_KEY' in line][0]
            key_value = key_line.split('=')[1].strip()
            print(f"   API Key in file: {key_value[:20]}...{key_value[-10:]}")

# Test 2: Load with load_dotenv
print(f"\n2. Loading with load_dotenv(dotenv_path=backend_env)...")
load_dotenv(dotenv_path=backend_env, override=True)
api_key = os.getenv('GROQ_API_KEY')
if api_key:
    print(f"   Loaded API Key: {api_key[:20]}...{api_key[-10:]}")
    print(f"   Full length: {len(api_key)} characters")
else:
    print("   ❌ No API key loaded!")

# Test 3: Check root .env
root_env = pathlib.Path('.env')
print(f"\n3. Root .env path: {root_env}")
print(f"   Exists: {root_env.exists()}")

if root_env.exists():
    with open(root_env, 'r') as f:
        content = f.read()
        if 'GROQ_API_KEY' in content:
            key_line = [line for line in content.split('\n') if 'GROQ_API_KEY' in line][0]
            key_value = key_line.split('=')[1].strip()
            print(f"   API Key in file: {key_value[:20]}...{key_value[-10:]}")

print("\n" + "="*60)
