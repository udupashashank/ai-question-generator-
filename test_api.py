#!/usr/bin/env python3
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('GROQ_API_KEY')
print('Testing API Key...')
print('Key loaded:', api_key[:20] + '...' if api_key else 'NOT FOUND')

try:
    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model='mixtral-8x7b-32768',
        messages=[{'role': 'user', 'content': 'Say hello'}],
        max_tokens=10
    )
    print('✅ API Key is VALID and working!')
    print('Response:', response.choices[0].message.content)
except Exception as e:
    print('❌ API Key Error:', str(e))
