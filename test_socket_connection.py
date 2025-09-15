#!/usr/bin/env python3
"""
Test script to verify Socket.IO connection
"""
import socketio
import time

def test_socket_connection():
    print("🧪 Testing Socket.IO connection...")
    
    # Create Socket.IO client
    sio = socketio.Client()
    
    @sio.event
    def connect():
        print("✅ Successfully connected to Socket.IO server!")
        
    @sio.event
    def disconnect():
        print("❌ Disconnected from Socket.IO server")
        
    @sio.event
    def connect_error(data):
        print(f"❌ Connection error: {data}")
        
    @sio.event
    def welcome(data):
        print(f"👋 Welcome message: {data}")
        
    # Test with localhost first
    try:
        print("\n🔌 Testing with localhost...")
        socket_url = "http://localhost:8001"
        print(f"🔌 Connecting to: {socket_url}")
        
        sio.connect(socket_url, transports=['websocket', 'polling'])
        
        # Wait a moment to receive the welcome message
        time.sleep(2)
        
        # Test joining a room
        print("🏠 Testing room join...")
        sio.emit('join_room', {'room': 'test', 'user_type': 'test'})
        
        # Wait a moment
        time.sleep(1)
        
        # Disconnect
        sio.disconnect()
        
        print("✅ Localhost Socket.IO connection test completed successfully!")
        
    except Exception as e:
        print(f"❌ Localhost Socket.IO connection test failed: {e}")
        
    # Test with IP address
    try:
        print("\n🔌 Testing with IP address...")
        socket_url = "http://192.168.18.102:8001"
        print(f"🔌 Connecting to: {socket_url}")
        
        sio.connect(socket_url, transports=['websocket', 'polling'])
        
        # Wait a moment to receive the welcome message
        time.sleep(2)
        
        # Test joining a room
        print("🏠 Testing room join...")
        sio.emit('join_room', {'room': 'test', 'user_type': 'test'})
        
        # Wait a moment
        time.sleep(1)
        
        # Disconnect
        sio.disconnect()
        
        print("✅ IP address Socket.IO connection test completed successfully!")
        
    except Exception as e:
        print(f"❌ IP address Socket.IO connection test failed: {e}")
        
if __name__ == "__main__":
    test_socket_connection()
