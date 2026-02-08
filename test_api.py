import requests
import json

BASE_URL = "http://localhost:8000"

def test_api():
    print("Testing Todo Application API...")
    
    # Test 1: Check if server is running
    try:
        response = requests.get(f"{BASE_URL}/", timeout=5)
        print(f"✅ Server is running: {response.status_code}")
        print(f"Response: {response.json()}")
    except requests.exceptions.ConnectionError:
        print("❌ Server is not running")
        return
    
    # Test 2: Test health endpoint
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        print(f"✅ Health check: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"❌ Health check failed: {e}")
    
    # Test 3: Test registration endpoint
    test_user = {
        "email": "test@example.com",
        "password": "TestPass123!",
        "name": "Test User"
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/auth/register",
            json=test_user,
            timeout=5
        )
        print(f"✅ Registration endpoint: {response.status_code}")
        if response.status_code == 201:
            print("✅ User registered successfully!")
            token_data = response.json()
            print(f"Token received: {len(token_data.get('access_token', ''))} chars")
            
            # Test 4: Test login with registered user
            login_data = {
                "email": test_user["email"],
                "password": test_user["password"]
            }
            
            login_response = requests.post(
                f"{BASE_URL}/api/auth/login",
                json=login_data,
                timeout=5
            )
            print(f"✅ Login endpoint: {login_response.status_code}")
            
            # Test 5: Test protected endpoint
            if login_response.status_code == 200:
                token = login_response.json()["access_token"]
                headers = {"Authorization": f"Bearer {token}"}
                
                me_response = requests.get(
                    f"{BASE_URL}/api/auth/me",
                    headers=headers,
                    timeout=5
                )
                print(f"✅ Protected endpoint: {me_response.status_code}")
                print(f"User info: {me_response.json()}")
                
        elif response.status_code == 400:
            print("⚠️ User already exists (expected if running multiple times)")
            
    except Exception as e:
        print(f"❌ Registration test failed: {e}")
    
    # Test 6: Test Swagger docs
    try:
        response = requests.get(f"{BASE_URL}/docs", timeout=5)
        print(f"✅ Swagger docs: {response.status_code}")
    except Exception as e:
        print(f"❌ Swagger docs failed: {e}")

if __name__ == "__main__":
    test_api()