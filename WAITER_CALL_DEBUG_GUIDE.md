# 🔍 Waiter Call System - Debugging Guide

## ✅ Backend Status: WORKING
- ✅ Socket.IO server is running
- ✅ HTTP endpoint is responding correctly
- ✅ Waiter calls are being emitted to "staff" room

## 🎯 Frontend Debugging Steps

### Step 1: Check Staff Portal Connection
1. **Open Staff Portal:** `http://192.168.1.71:5173/staff-login`
2. **Login Credentials:**
   - Phone: `987654321`
   - Password: `waiter123`
3. **Go to "Waiter Call" tab**
4. **Look for SocketDebug component** at the bottom

### Step 2: Check SocketDebug Component
In the SocketDebug component, you should see:
```
✅ Socket connected: true
🏠 Attempting to join staff room...
🏠 Room joined: staff as staff
```

**If you see "Socket connected: false":**
- Check browser console (F12) for connection errors
- Verify Socket.IO server is running
- Check network connectivity

### Step 3: Test Waiter Call
1. **Click "Test Waiter Call"** button in SocketDebug component
2. **Check debug logs** for:
   ```
   🔔 Waiter call received: Test Table - Test call from debug component
   ```
3. **Check WaiterCall component** for incoming call

### Step 4: Browser Console Debugging
1. **Open browser console** (F12)
2. **Look for these messages:**
   ```
   ✅ Connected to Socket.IO server
   🏠 Joined room: staff as staff
   🔔 New waiter call received: {...}
   ```

### Step 5: Test HTTP Endpoint
Run this command to test the backend:
```bash
python test_waiter_call.py
```

## 🚨 Common Issues & Solutions

### Issue 1: Socket.IO Not Connecting
**Symptoms:** "Socket connected: false" in SocketDebug
**Solutions:**
1. Check if Socket.IO server is running: `ps aux | grep socket_server`
2. Check browser console for connection errors
3. Verify `VITE_SOCKET_URL` in environment variables
4. Check firewall/network settings

### Issue 2: Room Not Joining
**Symptoms:** No "Room joined" message in SocketDebug
**Solutions:**
1. Check Socket.IO server logs for room joining events
2. Verify room joining logic in server
3. Check browser console for errors

### Issue 3: Waiter Calls Not Showing
**Symptoms:** Calls sent but not appearing in WaiterCall component
**Solutions:**
1. Check if WaiterCall component is listening to 'waiter_call' events
2. Verify room joining in WaiterCall component
3. Check browser console for errors
4. Verify event listener setup

### Issue 4: No Notifications/Audio
**Symptoms:** Calls appear but no notifications or audio
**Solutions:**
1. Check browser notification permissions
2. Check browser audio permissions
3. Check browser console for errors

## 🔧 Manual Testing Commands

### Test Socket.IO Server:
```bash
curl -X POST "http://192.168.1.71:8001/emit_waiter_call" \
  -H "Content-Type: application/json" \
  -d '{"table_number": "Test", "table_unique_id": "test123", "message": "Test"}'
```

### Test Frontend Connection:
1. Open browser console
2. Look for Socket.IO connection messages
3. Check for room joining confirmation

## 📱 Real-World Testing

### From Phone:
1. **Scan QR code** from phone
2. **Go to menu page**
3. **Click "Call Waiter"** button
4. **Add message** and click "Send Call"
5. **Check staff portal** for incoming call

### Expected Results:
- ✅ **SocketDebug** shows successful connection
- ✅ **WaiterCall** component displays incoming calls
- ✅ **Browser notifications** appear
- ✅ **Audio alerts** play
- ✅ **Call management** (acknowledge/complete) works

## 🎯 Success Indicators

When everything works correctly:
- ✅ **SocketDebug** shows: "Socket connected: true"
- ✅ **SocketDebug** shows: "Room joined: staff as staff"
- ✅ **WaiterCall** component displays incoming calls
- ✅ **Browser notifications** popup
- ✅ **Audio beep** sound plays
- ✅ **Call details** show correctly

## 🆘 If Still Not Working

1. **Check all browser console errors**
2. **Verify Socket.IO server logs**
3. **Test with different browser**
4. **Check network connectivity**
5. **Restart all servers**

The backend is confirmed working - the issue is likely in the frontend connection or event handling.
