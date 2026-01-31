import requests
import json

# Test the application
base_url = 'http://localhost:5000'

print("Testing AI Construction Planner...")
print("=" * 50)

# Test 1: Home page
print("\n1. Testing home page...")
try:
    response = requests.get(base_url)
    if response.status_code == 200:
        print("   ✅ Home page loads successfully")
        print(f"   Response size: {len(response.text)} bytes")
    else:
        print(f"   ❌ Home page failed: {response.status_code}")
except Exception as e:
    print(f"   ❌ Error: {e}")

# Test 2: Ollama status
print("\n2. Testing Ollama status API...")
try:
    response = requests.get(f'{base_url}/api/ollama-status')
    if response.status_code == 200:
        data = response.json()
        print(f"   ✅ Status API works")
        print(f"   AI Available: {data.get('available')}")
    else:
        print(f"   ❌ Status API failed: {response.status_code}")
except Exception as e:
    print(f"   ❌ Error: {e}")

# Test 3: Translations API
print("\n3. Testing translations API...")
try:
    response = requests.get(f'{base_url}/api/translations/en')
    if response.status_code == 200:
        data = response.json()
        print(f"   ✅ Translations API works")
        print(f"   Keys loaded: {len(data)} translation keys")
    else:
        print(f"   ❌ Translations API failed: {response.status_code}")
except Exception as e:
    print(f"   ❌ Error: {e}")

# Test 4: Generate plan
print("\n4. Testing project plan generation...")
try:
    test_data = {
        "built_up_area": 1500,
        "floors": 3,
        "timeline_days": 120,
        "building_type": "G+2"
    }
    response = requests.post(
        f'{base_url}/api/generate-plan',
        json=test_data,
        headers={'Content-Type': 'application/json'}
    )
    if response.status_code == 200:
        data = response.json()
        print(f"   ✅ Plan generation works!")
        if 'cost_breakdown' in data:
            cost = data['cost_breakdown']['total_project_cost']
            print(f"   Total Cost: ₹{cost:,.0f}")
        if 'blueprint_svg' in data:
            svg_len = len(data['blueprint_svg'])
            print(f"   Blueprint generated: {svg_len} bytes")
        if 'labor_requirements' in data:
            workers = data['labor_requirements']['average_workers_needed']
            print(f"   Workers needed: {workers}")
    else:
        print(f"   ❌ Plan generation failed: {response.status_code}")
        print(f"   Error: {response.text[:200]}")
except Exception as e:
    print(f"   ❌ Error: {e}")

print("\n" + "=" * 50)
print("All tests completed!")
