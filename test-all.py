import requests
import json
import sys

def test_backend():
    print("🧪 Testing Backend API...")
    print("=" * 50)
    
    base_url = "http://localhost:8000"
    
    # Test 1: Basic connectivity
    print("\n1. Testing basic connectivity:")
    try:
        response = requests.get(f"{base_url}/", timeout=3)
        print(f"   ✅ GET /: {response.status_code}")
        print(f"   Response: {response.json()}")
    except Exception as e:
        print(f"   ❌ Failed: {e}")
        return False
    
    # Test 2: Health endpoint
    print("\n2. Testing health endpoint:")
    try:
        response = requests.get(f"{base_url}/health", timeout=3)
        print(f"   ✅ GET /health: {response.status_code}")
        print(f"   Response: {response.json()}")
    except Exception as e:
        print(f"   ❌ Failed: {e}")
    
    # Test 3: Test endpoint
    print("\n3. Testing test endpoint:")
    try:
        response = requests.get(f"{base_url}/test", timeout=3)
        print(f"   ✅ GET /test: {response.status_code}")
        print(f"   Response: {response.json()}")
    except Exception as e:
        print(f"   ❌ Failed: {e}")
    
    # Test 4: Registration endpoint (CORS test)
    print("\n4. Testing registration endpoint (CORS):")
    test_user = {
        "email": f"test{requests.get('http://worldtimeapi.org/api/timezone/Etc/UTC').json()['unixtime']}@example.com",
        "password": "Test123!",
        "name": "Test User"
    }
    
    try:
        # First test OPTIONS (CORS preflight)
        options_response = requests.options(
            f"{base_url}/api/auth/register",
            headers={
                "Origin": "http://localhost:3000",
                "Access-Control-Request-Method": "POST",
                "Access-Control-Request-Headers": "Content-Type",
            },
            timeout=3
        )
        print(f"   ✅ OPTIONS /api/auth/register: {options_response.status_code}")
        
        # Then test POST
        post_response = requests.post(
            f"{base_url}/api/auth/register",
            json=test_user,
            headers={
                "Origin": "http://localhost:3000",
                "Content-Type": "application/json",
            },
            timeout=3
        )
        print(f"   ✅ POST /api/auth/register: {post_response.status_code}")
        
        if post_response.status_code == 201:
            print("   🎉 Registration successful!")
            data = post_response.json()
            print(f"   Token: {data.get('access_token', '')[:20]}...")
            print(f"   User: {data.get('user', {}).get('email')}")
        else:
            print(f"   Response: {post_response.text[:200]}")
            
    except Exception as e:
        print(f"   ❌ Failed: {e}")
    
    # Test 5: Swagger docs
    print("\n5. Testing Swagger documentation:")
    try:
        response = requests.get(f"{base_url}/docs", timeout=3)
        print(f"   ✅ GET /docs: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Failed: {e}")
    
    print("\n" + "=" * 50)
    print("✅ Backend tests completed!")
    return True

def test_frontend_connection():
    print("\n\n🌐 Testing Frontend-to-Backend Connection...")
    print("=" * 50)
    
    # Simulate browser request
    import urllib.request
    import urllib.error
    
    try:
        # Test if frontend is accessible
        response = urllib.request.urlopen("http://localhost:3000", timeout=3)
        print(f"   ✅ Frontend is running: {response.status}")
    except Exception as e:
        print(f"   ❌ Frontend not accessible: {e}")
        print("   💡 Start frontend with: cd frontend && npm run dev")
    
    print("\n" + "=" * 50)
    print("💡 Next steps:")
    print("1. Start backend: cd backend && uvicorn main:app --reload")
    print("2. Start frontend: cd frontend && npm run dev")
    print("3. Open browser: http://localhost:3000")
    print("4. Check browser console for errors")

if __name__ == "__main__":
    test_backend()
    test_frontend_connection()