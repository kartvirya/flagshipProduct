#!/usr/bin/env python3
"""
Restaurant Management System - Server Startup Script
Runs both Django backend and Socket.IO server simultaneously
"""

import subprocess
import sys
import time
import signal
import os

def signal_handler(sig, frame):
    print("\n🛑 Shutting down servers...")
    sys.exit(0)

def start_servers():
    """Start both Django and Socket.IO servers"""
    processes = []
    
    try:
        print("🚀 Starting Restaurant Management System servers...")
        print("=" * 50)
        
        # Start Django server
        print("📱 Starting Django server on port 8000...")
        django_process = subprocess.Popen([
            sys.executable, 'manage.py', 'runserver', '0.0.0.0:8000'
        ], cwd='backend')
        processes.append(django_process)
        
        # Wait a moment for Django to start
        time.sleep(2)
        
        # Start Socket.IO server
        print("🔌 Starting Socket.IO server on port 8001...")
        socket_process = subprocess.Popen([
            sys.executable, 'socket_server.py'
        ], cwd='.')
        processes.append(socket_process)
        
        print("=" * 50)
        print("✅ All servers started successfully!")
        print("📱 Django Backend: http://localhost:8000")
        print("🔌 Socket.IO Server: http://localhost:8001")
        print("🌐 Frontend: http://localhost:5173 (or 5174)")
        print("=" * 50)
        print("Press Ctrl+C to stop all servers")
        print("=" * 50)
        
        # Wait for processes
        for process in processes:
            process.wait()
            
    except KeyboardInterrupt:
        print("\n🛑 Stopping servers...")
        for process in processes:
            try:
                process.terminate()
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
        print("✅ All servers stopped")
        
    except Exception as e:
        print(f"❌ Error starting servers: {e}")
        for process in processes:
            try:
                process.terminate()
            except:
                pass
        sys.exit(1)

if __name__ == '__main__':
    # Set up signal handler for graceful shutdown
    signal.signal(signal.SIGINT, signal_handler)
    
    # Check if we're in the right directory
    if not os.path.exists('backend'):
        print("❌ Error: Please run this script from the project root directory")
        print("   Expected structure: digitalqr/")
        print("   ├── backend/")
        print("   ├── frontend/")
        print("   ├── socket_server.py")
        print("   └── run_servers.py")
        sys.exit(1)
    
    start_servers()
