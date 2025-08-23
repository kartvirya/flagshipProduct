# Socket.IO Integration for Real-Time Order Updates

This document explains the Socket.IO integration that enables real-time order updates and tracking in the Restaurant Management System.

## 🚀 Features

- **Real-time order status updates** - Orders update instantly across all connected clients
- **Live order tracking** - Customers can track their orders in real-time
- **Admin notifications** - Instant notifications for new orders
- **Room-based communication** - Different user types join different rooms
- **Automatic reconnection** - Handles connection drops gracefully

## 📁 File Structure

```
backend/
├── socket_server.py          # Socket.IO server implementation
├── run_servers.py           # Python script to run both servers
└── cafe/api_views.py        # Updated with Socket.IO events

frontend/
├── src/context/
│   └── SocketContext.tsx    # Socket.IO context and hooks
├── src/components/
│   ├── OrderManagement.tsx  # Updated with real-time updates
│   ├── OrderTracking.tsx    # Updated with real-time tracking
│   └── Notification.tsx     # Notification component
└── package.json             # Updated with socket.io-client

start_servers.sh             # Shell script to start both servers
```

## 🔧 Setup Instructions

### 1. Install Dependencies

**Backend:**
```bash
cd backend
pip install python-socketio eventlet
```

**Frontend:**
```bash
cd frontend
npm install socket.io-client
```

### 2. Start the Servers

**Option 1: Using the shell script (Recommended)**
```bash
./start_servers.sh
```

**Option 2: Manual start**
```bash
# Terminal 1 - Django server
cd backend
python manage.py runserver 0.0.0.0:8000

# Terminal 2 - Socket.IO server
cd backend
python socket_server.py
```

**Option 3: Using Python script**
```bash
cd backend
python run_servers.py
```

### 3. Start Frontend
```bash
cd frontend
npm run dev
```

## 🔌 Socket.IO Events

### Server Events (Backend)

#### Connection Events
- `connect` - Client connects
- `disconnect` - Client disconnects

#### Room Management
- `join_room` - Join a specific room (admin, staff, tracking)
- `leave_room` - Leave a room

#### Order Events
- `order_status_update` - Update order status
- `new_order_created` - New order created
- `order_tracking_request` - Request order tracking

### Client Events (Frontend)

#### Connection Events
- `welcome` - Welcome message from server
- `room_joined` - Confirmation of room join
- `room_left` - Confirmation of room leave

#### Order Events
- `order_updated` - Order status updated
- `new_order` - New order received
- `order_status` - Order status for tracking
- `error` - Error message

## 🏠 Room System

### Room Types
- **`admin`** - Administrators and managers
- **`staff`** - Staff members
- **`tracking_{order_id}`** - Order-specific tracking rooms

### Auto-Join Logic
- **Admins/Managers** → Join `admin` room
- **Staff** → Join `staff` room
- **Customers** → Join tracking room when viewing order

## 📱 Usage Examples

### Real-Time Order Management
```typescript
import { useSocket } from '../context/SocketContext';

const OrderManagement = () => {
  const { socket, isConnected } = useSocket();

  useEffect(() => {
    if (!socket) return;

    // Listen for new orders
    socket.on('new_order', (data) => {
      console.log('New order:', data.order);
      // Update UI or show notification
    });

    // Listen for order updates
    socket.on('order_updated', (data) => {
      console.log('Order updated:', data);
      // Update order status in UI
    });
  }, [socket]);
};
```

### Real-Time Order Tracking
```typescript
import { useSocket } from '../context/SocketContext';

const OrderTracking = () => {
  const { requestOrderTracking } = useSocket();

  useEffect(() => {
    // Request real-time tracking for order
    requestOrderTracking(orderId, tableId, roomId);
  }, [orderId]);
};
```

## 🔄 Real-Time Updates

### Order Status Updates
1. Admin updates order status via API
2. Django view emits Socket.IO event
3. All connected clients receive update
4. UI updates automatically

### New Order Notifications
1. Customer places order
2. Django creates order and emits event
3. Admin/staff receive notification
4. Order list updates automatically

### Order Tracking
1. Customer opens tracking page
2. Frontend requests tracking for specific order
3. Socket.IO joins order-specific room
4. Real-time updates sent to tracking room

## 🛠️ Configuration

### Socket.IO Server Configuration
```python
# socket_server.py
sio = socketio.Server(
    cors_allowed_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
        # Add your frontend URLs
    ],
    async_mode='eventlet'
)
```

### Frontend Configuration
```typescript
// SocketContext.tsx
const socketInstance = io('http://localhost:8001', {
    transports: ['websocket', 'polling'],
    autoConnect: true,
    reconnection: true,
    reconnectionAttempts: 5,
    reconnectionDelay: 1000,
});
```

## 🐛 Troubleshooting

### Common Issues

1. **Connection refused**
   - Ensure Socket.IO server is running on port 8001
   - Check firewall settings

2. **CORS errors**
   - Verify frontend URL is in `cors_allowed_origins`
   - Check browser console for CORS errors

3. **Events not received**
   - Check browser console for connection status
   - Verify room joining logic
   - Check server logs for event emission

4. **Reconnection issues**
   - Check network connectivity
   - Verify reconnection settings in frontend

### Debug Mode
Enable debug logging in Socket.IO server:
```python
import logging
logging.getLogger('socketio').setLevel(logging.DEBUG)
logging.getLogger('engineio').setLevel(logging.DEBUG)
```

## 📊 Performance Considerations

- **Connection pooling** - Socket.IO handles multiple connections efficiently
- **Room-based messaging** - Reduces unnecessary broadcasts
- **Automatic reconnection** - Handles network issues gracefully
- **Event filtering** - Only relevant events sent to specific rooms

## 🔒 Security Considerations

- **CORS configuration** - Only allow trusted origins
- **Room access control** - Users can only join appropriate rooms
- **Event validation** - Validate all incoming events
- **Rate limiting** - Consider implementing rate limiting for events

## 🚀 Production Deployment

For production deployment:

1. **Use production WSGI server** (Gunicorn + eventlet)
2. **Configure reverse proxy** (Nginx) for Socket.IO
3. **Set up SSL/TLS** for secure WebSocket connections
4. **Configure environment variables** for URLs and ports
5. **Set up monitoring** for Socket.IO connections

Example Nginx configuration:
```nginx
location /socket.io/ {
    proxy_pass http://localhost:8001;
    proxy_http_version 1.1;
    proxy_set_header Upgrade $http_upgrade;
    proxy_set_header Connection "upgrade";
    proxy_set_header Host $host;
}
```
