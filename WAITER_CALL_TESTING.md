# Waiter Call System - Testing Guide

## ✅ Fixed Issues

### 1. Room Mismatch Issue
**Problem:** Waiter calls were being emitted to "waiters" room but staff portal was joining "staff" room
**Solution:** Updated Socket.IO server to emit calls to "staff" room and updated frontend to join "staff" room

### 2. Added Debugging
- Added console logs to track waiter call events
- Added room joining confirmation logs

## 🧪 Testing Steps

### Step 1: Staff Portal Setup
1. **Login to Staff Portal:** `http://192.168.1.71:5173/staff-login`
   - Phone: `987654321`
   - Password: `waiter123`
2. **Go to "Waiter Call" tab**
3. **Open browser console** (F12) to see debug logs
4. **Look for these console messages:**
   ```
   🏠 Joining staff room for waiter calls...
   ✅ Connected to Socket.IO server
   🏠 Client [ID] joined room: staff as staff
   ```

### Step 2: Test Waiter Call
1. **From phone:** Scan QR code and go to menu page
2. **Click "Call Waiter"** button
3. **Add message** (optional) and click "Send Call"
4. **Check staff portal** for incoming call

### Step 3: Expected Console Logs

#### Staff Portal Console:
```
🏠 Joining staff room for waiter calls...
🔔 New waiter call received: {id: "call_...", table_number: "...", ...}
🎵 Starting ringtone for call: call_...
```

#### Socket.IO Server Logs:
```
🏠 Client [ID] joined room: staff as staff
🔔 Waiter call from table [table_number] (ID: call_...)
```

## 🔧 Troubleshooting

### If calls still not showing:

1. **Check Socket.IO Connection:**
   - Open browser console on staff portal
   - Look for "✅ Connected to Socket.IO server"
   - Look for "🏠 Client joined room: staff as staff"

2. **Check Room Joining:**
   - Console should show: "🏠 Joining staff room for waiter calls..."
   - Server logs should show: "Client joined room: staff as staff"

3. **Test HTTP Endpoint:**
   ```bash
   curl -X POST "http://192.168.1.71:8001/emit_waiter_call" \
     -H "Content-Type: application/json" \
     -d '{"table_number": "Test", "table_unique_id": "test123", "message": "Test"}'
   ```

4. **Check Browser Notifications:**
   - Ensure notifications are enabled
   - Check if audio plays (beep sound)

### Common Issues:

1. **No console logs:** Socket.IO not connected
2. **No room joining:** Staff portal not properly connected
3. **No notifications:** Browser notifications disabled
4. **No audio:** Browser audio permissions blocked

## 🎯 Success Indicators

### Staff Portal Should Show:
- ✅ **Incoming call** in the waiter call list
- ✅ **Browser notification** popup
- ✅ **Audio beep** sound
- ✅ **Call details** (table number, message)
- ✅ **Acknowledge/Complete** buttons

### Console Should Show:
- ✅ "🏠 Joining staff room for waiter calls..."
- ✅ "🔔 New waiter call received: ..."
- ✅ "🎵 Starting ringtone for call: ..."

## 📱 Real Testing

1. **Use real phone** to scan QR code
2. **Call waiter** from menu page
3. **Check staff portal** on laptop
4. **Verify notifications** and audio work
5. **Test acknowledge/complete** flow

The waiter call system should now work correctly! 🎉
