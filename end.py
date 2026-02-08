#!/usr/bin/env python3
"""
Test backend endpoints
"""

import requests
import json

def test_endpoints():
    base_url = "http://localhost:8000"
    
    print("🔍 Testing Backend Endpoints")
    print("=" * 60)
    
    endpoints = [
        "/",
        "/health",
        "/test",
        "/api/auth/register",
        "/api/auth/login",
        "/api/auth/me",
        "/api/auth/logout",
        "/api/tasks",
        "/docs",
    ]
    
    for endpoint in endpoints:
        url = base_url + endpoint
        print(f"\n📡 {endpoint}:")
        
        try:
            if endpoint == "/api/auth/register":
                # Test POST
                test_data = {
                    "email": f"test-endpoint{requests.get('http://worldtimeapi.org/api/timezone/Etc/UTC').json()['unixtime']}@example.com",
                    "password": "Test123!",
                    "name": "Endpoint Test"
                }
                response = requests.post(url, json=test_data, timeout=3)
                print(f"   POST: {response.status_code}")
                
            elif endpoint == "/api/auth/login":
                # Test POST
                test_data = {
                    "email": "test1770504840403@example.com",
                    "password": "Test123!"
                }
                response = requests.post(url, json=test_data, timeout=3)
                print(f"   POST: {response.status_code}")
                
            elif endpoint == "/api/auth/me":
                # This requires authentication
                print("   ⚠️ Requires authentication")
                # Test with a dummy token
                headers = {"Authorization": "Bearer dummy-token"}
                response = requests.get(url, headers=headers, timeout=3)
                print(f"   GET with token: {response.status_code}")
                if response.status_code == 401:
                    print("   ✅ Correctly returns 401 for invalid token")
                
            else:
                # Test GET
                response = requests.get(url, timeout=3)
                print(f"   GET: {response.status_code}")
                
                if response.status_code == 200:
                    try:
                        data = response.json()
                        print(f"   Response: {json.dumps(data)[:100]}...")
                    except:
                        pass
                        
        except requests.exceptions.ConnectionError:
            print("   ❌ Connection failed - backend not running")
        except Exception as e:
            print(f"   ❌ Error: {e}")

if __name__ == "__main__":
    test_endpoints()