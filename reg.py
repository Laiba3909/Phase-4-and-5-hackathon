#!/usr/bin/env python3
"""
Simple registration test without external dependencies
"""

import requests
import json
import time

def test_registration_simple():
    """Test registration with simple email generation."""
    
    base_url = "http://localhost:8000"
    
    print("🧪 Testing User Registration (Simple Test)")
    print("=" * 60)
    
    # First, check if backend is running
    try:
        response = requests.get(f"{base_url}/health", timeout=3)
        print(f"✅ Backend is running: {response.status_code}")
        print(f"   Response: {response.json()}")
    except Exception as e:
        print(f"❌ Backend is not running: {e}")
        return False
    
    # Generate unique email using timestamp
    timestamp = int(time.time() * 1000)
    test_user = {
        "email": f"test{timestamp}@example.com",
        "password": "Test123!",
        "name": "Test User"
    }
    
    print(f"\n📝 Test user: {test_user['email']}")
    print(f"   Name: {test_user['name']}")
    
    # Test OPTIONS first (CORS preflight)
    print("\n1. Testing CORS preflight (OPTIONS):")
    try:
        options_response = requests.options(
            f"{base_url}/api/auth/register",
            headers={
                "Origin": "http://localhost:3000",
                "Access-Control-Request-Method": "POST",
                "Access-Control-Request-Headers": "Content-Type",
            },
            timeout=3
        )
        print(f"   Status: {options_response.status_code}")
        
        # Check CORS headers
        cors_found = False
        for key, value in options_response.headers.items():
            if 'access-control' in key.lower():
                print(f"   ✅ {key}: {value}")
                cors_found = True
        
        if not cors_found:
            print("   ⚠️  No CORS headers in OPTIONS response")
            
    except Exception as e:
        print(f"   ❌ OPTIONS failed: {e}")
    
    # Test POST registration
    print("\n2. Testing registration (POST):")
    try:
        post_response = requests.post(
            f"{base_url}/api/auth/register",
            json=test_user,
            headers={
                "Origin": "http://localhost:3000",
                "Content-Type": "application/json",
            },
            timeout=10  # Longer timeout for database operations
        )
        
        print(f"   Status: {post_response.status_code}")
        
        # Check response headers
        print(f"   Response headers:")
        headers_found = False
        for key, value in post_response.headers.items():
            if any(x in key.lower() for x in ['access-control', 'content-type']):
                print(f"     {key}: {value}")
                headers_found = True
        
        if not headers_found:
            print("     (No relevant headers found)")
        
        # Check response body
        if post_response.status_code in [200, 201]:
            try:
                data = post_response.json()
                print(f"\n🎉 Registration successful!")
                print(f"   Token received: {len(data.get('access_token', ''))} characters")
                print(f"   User ID: {data.get('user', {}).get('id', 'N/A')}")
                print(f"   User Email: {data.get('user', {}).get('email', 'N/A')}")
                return True
            except Exception as e:
                print(f"   ❌ Could not parse JSON response: {e}")
                print(f"   Raw response: {post_response.text[:200]}")
        else:
            print(f"\n❌ Registration failed with status: {post_response.status_code}")
            print(f"   Response: {post_response.text[:500]}")
            
            # Try to parse error
            try:
                error_data = post_response.json()
                print(f"   Error details: {json.dumps(error_data, indent=2)}")
            except:
                pass
                
    except requests.exceptions.ConnectionError:
        print("   ❌ Connection refused - Backend might have crashed")
    except requests.exceptions.Timeout:
        print("   ❌ Request timed out - Backend might be stuck")
    except Exception as e:
        print(f"   ❌ Request failed: {type(e).__name__}: {e}")
    
    return False

def test_without_cors():
    """Test without CORS headers to see if that's the issue."""
    
    print("\n🔍 Testing without CORS headers...")
    print("=" * 60)
    
    base_url = "http://localhost:8000"
    timestamp = int(time.time() * 1000)
    test_user = {
        "email": f"nocors{timestamp}@example.com",
        "password": "Test123!",
        "name": "No CORS Test"
    }
    
    try:
        response = requests.post(
            f"{base_url}/api/auth/register",
            json=test_user,
            timeout=10
        )
        
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text[:200]}")
        
        if response.status_code in [200, 201]:
            print("✅ Works without CORS headers")
            return True
        else:
            print("❌ Also fails without CORS headers")
            
    except Exception as e:
        print(f"❌ Request failed: {e}")
    
    return False

if __name__ == "__main__":
    print("🚀 Todo Application Registration Test")
    print("=" * 60)
    
    # Test with CORS headers
    success = test_registration_simple()
    
    if not success:
        print("\n" + "=" * 60)
        print("⚠️  Registration with CORS headers failed")
        print("\nTrying without CORS headers...")
        test_without_cors()
    
    print("\n" + "=" * 60)
    print("🔧 Diagnostic Summary:")
    print("1. Backend is running (GET endpoints work)")
    print("2. Issue is likely with:")
    print("   - Database table name conflicts ('user' vs 'users')")
    print("   - SQLModel model configuration")
    print("   - Database constraints or foreign keys")
    
    print("\n💡 Quick fixes to try:")
    print("1. Check backend logs for database errors")
    print("2. Verify table names match SQLModel models")
    print("3. Try renaming 'user' table to 'users' in Neon")
    print("4. Or update SQLModel to use existing table names")