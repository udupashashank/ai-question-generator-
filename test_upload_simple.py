import requests

# Test the upload endpoint
url = 'http://localhost:5001/api/upload'

# Create a simple test file
files = {'file': ('test.txt', b'This is test content', 'text/plain')}
data = {'type': 'syllabus'}

print("Testing upload endpoint...")
try:
    response = requests.post(url, files=files, data=data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
except Exception as e:
    print(f"Error: {e}")
