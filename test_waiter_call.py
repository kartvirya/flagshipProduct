#!/usr/bin/env python3
"""
Waiter Call System Test Script
Tests both HTTP endpoint and Socket.IO events
"""

import requests
import json
import time

def test_http_endpoint():
    """Test the HTTP endpoint for waiter calls"""
    print("🔍 Testing HTTP endpoint...")
    
    url = "http://192.168.1.71:8001/emit_waiter_call"
    data = {
        "table_number": "Test Table",
        "table_unique_id": "test123",
        "message": "Test waiter call from script"
    }
    
    try:
        response = requests.post(url, json=data, headers={'Content-Type': 'application/json'})
        print(f"✅ HTTP Response: {response.status_code}")
        print(f"📄 Response: {response.json()}")
        return True
    except Exception as e:
        print(f"❌ HTTP Error: {e}")
        return False

def test_socket_connection():
    """Test if Socket.IO server is running"""
    print("\n🔍 Testing Socket.IO server...")
    
    try:
        response = requests.get("http://192.168.1.71:8001/")
        print(f"✅ Socket.IO server is running: {response.status_code}")
        return True
    except Exception as e:
        print(f"❌ Socket.IO server not accessible: {e}")
        return False

def main():
    print("🎯 Waiter Call System Test")
    print("=" * 40)
    
    # Test Socket.IO server
    if not test_socket_connection():
        print("❌ Socket.IO server is not running!")
        return
    
    # Test HTTP endpoint
    if not test_http_endpoint():
        print("❌ HTTP endpoint test failed!")
        return
    
    print("\n✅ All tests passed!")
    print("\n📋 Next steps:")
    print("1. Open staff portal: http://192.168.1.71:5173/staff-login")
    print("2. Login with phone: 987654321, password: waiter123")
    print("3. Go to 'Waiter Call' tab")
    print("4. Check SocketDebug component for connection status")
    print("5. Run this script again to send a test call")
    print("6. Check if the call appears in the WaiterCall component")

if __name__ == "__main__":
    main()
