"""
Test if the index route works
"""
from app import app

with app.test_client() as client:
    try:
        response = client.get('/')
        print(f"Status: {response.status_code}")
        print(f"Data length: {len(response.data)}")
        if response.status_code != 200:
            print(f"Response: {response.data.decode()}")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
