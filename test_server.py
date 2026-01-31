import requests

try:
    response = requests.get('http://localhost:5000/')
    print(f"Status Code: {response.status_code}")
    print(f"Content Length: {len(response.text)}")
    print(f"First 500 chars: {response.text[:500]}")
except Exception as e:
    print(f"Error: {e}")
