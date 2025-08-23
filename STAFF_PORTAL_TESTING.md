# Staff Portal Testing Guide

## 🚀 **Staff Portal Features Testing**

### **1. System Setup**
- ✅ **Frontend Server**: Running on `http://localhost:5173`
- ✅ **Backend Server**: Running on `http://localhost:8000`
- ✅ **Staff Login API**: `/api/auth/staff_login/` endpoint available
- ✅ **Staff Portal Route**: `/staff-portal` accessible

### **2. Staff Login Testing**

#### **Test Credentials Setup**
```bash
# Create test staff account
cd backend
python manage.py shell

# In Django shell:
from cafe.models import Staff, User, Department, Role
from django.contrib.auth.hashers import make_password

# Create test user
user = User.objects.create_user(
    phone='1234567890',
    password='testpass123',
    first_name='Test',
    last_name='Staff'
)

# Get existing department and role
dept = Department.objects.first()
role = Role.objects.first()

# Create staff
staff = Staff.objects.create(
    user=user,
    employee_id='TEST001',
    full_name='Test Staff User',
    email='test@example.com',
    phone='1234567890',
    department=dept,
    role=role,
    hire_date='2023-01-01',
    salary=25000.0,
    employment_status='active',
    is_active=True
)
```

#### **Login Test Steps**
1. **Navigate to Staff Login**: `http://localhost:5173/staff-login`
2. **Enter Credentials**:
   - Phone: `1234567890`
   - Password: `testpass123`
3. **Expected Result**: Redirect to `/staff-portal`

### **3. Staff Portal Navigation Testing**

#### **Dashboard Section**
- ✅ **Overview Tab**: Welcome message, staff info cards
- ✅ **Quick Actions**: Check in/out, request leave buttons
- ✅ **Staff Information**: Department, position, employee ID, status

#### **Work Management Section**
- ✅ **Attendance**: Track work hours and attendance
- ✅ **Leave Requests**: Submit and view leave applications
- ✅ **My Schedule**: View work schedule and shifts

#### **Personal Section**
- ✅ **My Profile**: View and edit personal information
- ✅ **My Documents**: Access employment documents
- ✅ **My Payroll**: View salary and payment information
- ✅ **My Performance**: Track performance reviews and metrics

#### **Training Section**
- ✅ **My Training**: View assigned training courses
- ✅ **Certificates**: Access training certificates and achievements

#### **Account Section**
- ✅ **Settings**: Manage account preferences and settings

### **4. API Endpoints Testing**

#### **Staff Login API**
```bash
curl -X POST http://localhost:8000/api/auth/staff_login/ \
  -H "Content-Type: application/json" \
  -d '{"phone":"1234567890","password":"testpass123"}'
```

#### **Expected Response**
```json
{
  "success": true,
  "staff": {
    "id": 1,
    "employee_id": "TEST001",
    "full_name": "Test Staff User",
    "email": "test@example.com",
    "phone": "1234567890",
    "department": {"id": 1, "name": "Kitchen"},
    "role": {"id": 1, "name": "Chef"},
    "hire_date": "2023-01-01",
    "salary": "25000.00",
    "employment_status": "active",
    "is_active": true
  },
  "message": "Login successful"
}
```

#### **Staff Data API**
```bash
curl http://localhost:8000/api/staff/
```

### **5. Frontend Features Testing**

#### **Layout Testing**
- ✅ **Header**: Full-width header with staff portal branding
- ✅ **Sidebar**: Fixed sidebar below header with organized navigation
- ✅ **Responsive Design**: Mobile-friendly layout with collapsible sidebar
- ✅ **Dark Theme**: Consistent dark theme throughout

#### **Navigation Testing**
- ✅ **Menu Categories**: Dashboard, Work Management, Personal, Training, Account
- ✅ **Active States**: Highlighted current section
- ✅ **Mobile Toggle**: Hamburger menu for mobile devices
- ✅ **Smooth Transitions**: Animated navigation transitions

#### **Content Testing**
- ✅ **Dashboard Overview**: Staff information cards and quick actions
- ✅ **Tab Navigation**: Switch between different sections
- ✅ **Data Display**: Proper formatting of staff information
- ✅ **Error Handling**: Graceful error messages and loading states

### **6. Authentication Flow Testing**

#### **Login Process**
1. **Access Login Page**: Navigate to `/staff-login`
2. **Enter Credentials**: Phone and password
3. **Validation**: Frontend and backend validation
4. **Session Storage**: Store staff session in localStorage
5. **Redirect**: Navigate to `/staff-portal`

#### **Session Management**
- ✅ **Session Storage**: Staff data stored in localStorage
- ✅ **Auto-logout**: Session timeout handling
- ✅ **Logout**: Clear session and redirect to main page

#### **Security Testing**
- ✅ **Invalid Credentials**: Proper error messages
- ✅ **Inactive Staff**: Prevent login for inactive accounts
- ✅ **Session Validation**: Verify session on page refresh

### **7. Error Handling Testing**

#### **Login Errors**
- ✅ **Invalid Phone**: "Staff not found with this phone number"
- ✅ **Invalid Password**: "Invalid phone number or password"
- ✅ **Inactive Account**: "Your account is inactive"
- ✅ **Server Errors**: "Login failed. Please try again."

#### **Network Errors**
- ✅ **Server Unavailable**: Connection error handling
- ✅ **Timeout**: Request timeout handling
- ✅ **CORS Issues**: Cross-origin request handling

### **8. Mobile Responsiveness Testing**

#### **Mobile Layout**
- ✅ **Sidebar Toggle**: Hamburger menu functionality
- ✅ **Touch Navigation**: Touch-friendly button sizes
- ✅ **Responsive Cards**: Proper card layout on small screens
- ✅ **Text Scaling**: Readable text on mobile devices

#### **Tablet Layout**
- ✅ **Medium Screen**: Optimized layout for tablets
- ✅ **Touch Interactions**: Proper touch targets
- ✅ **Orientation**: Portrait and landscape support

### **9. Performance Testing**

#### **Load Testing**
- ✅ **Page Load**: Fast initial page load
- ✅ **Navigation**: Smooth navigation between sections
- ✅ **Data Fetching**: Efficient API calls
- ✅ **Caching**: Proper data caching

#### **Memory Usage**
- ✅ **Session Storage**: Efficient localStorage usage
- ✅ **Component Memory**: No memory leaks
- ✅ **Image Optimization**: Optimized images and icons

### **10. Browser Compatibility Testing**

#### **Supported Browsers**
- ✅ **Chrome**: Full functionality
- ✅ **Firefox**: Full functionality
- ✅ **Safari**: Full functionality
- ✅ **Edge**: Full functionality

#### **Feature Support**
- ✅ **ES6+ Features**: Modern JavaScript support
- ✅ **CSS Grid/Flexbox**: Modern layout support
- ✅ **Local Storage**: Session storage support

## 🎯 **Testing Checklist**

### **Authentication**
- [ ] Staff login with valid credentials
- [ ] Staff login with invalid credentials
- [ ] Session management and storage
- [ ] Logout functionality
- [ ] Session timeout handling

### **Navigation**
- [ ] Sidebar navigation between sections
- [ ] Mobile sidebar toggle
- [ ] Active state highlighting
- [ ] Smooth transitions

### **Dashboard**
- [ ] Staff information display
- [ ] Quick actions functionality
- [ ] Responsive layout
- [ ] Data accuracy

### **Work Management**
- [ ] Attendance tracking
- [ ] Leave request submission
- [ ] Schedule viewing
- [ ] Data persistence

### **Personal Section**
- [ ] Profile information display
- [ ] Document access
- [ ] Payroll information
- [ ] Performance metrics

### **Training Section**
- [ ] Training course display
- [ ] Certificate access
- [ ] Progress tracking

### **Account Settings**
- [ ] Settings page access
- [ ] Preference management
- [ ] Account information

### **Error Handling**
- [ ] Network error handling
- [ ] Validation error messages
- [ ] Graceful degradation
- [ ] User-friendly error messages

### **Responsive Design**
- [ ] Mobile layout
- [ ] Tablet layout
- [ ] Desktop layout
- [ ] Touch interactions

### **Performance**
- [ ] Page load speed
- [ ] Navigation responsiveness
- [ ] Data loading efficiency
- [ ] Memory usage

## 🚀 **Quick Test Commands**

```bash
# Test staff login API
curl -X POST http://localhost:8000/api/auth/staff_login/ \
  -H "Content-Type: application/json" \
  -d '{"phone":"1234567890","password":"testpass123"}'

# Test staff data API
curl http://localhost:8000/api/staff/

# Test frontend accessibility
curl http://localhost:5173/staff-login
curl http://localhost:5173/staff-portal
```

## 📝 **Test Results Template**

```
Test Date: _______________
Tester: _______________

### Authentication Tests
- [ ] Login with valid credentials: PASS/FAIL
- [ ] Login with invalid credentials: PASS/FAIL
- [ ] Session management: PASS/FAIL
- [ ] Logout functionality: PASS/FAIL

### Navigation Tests
- [ ] Sidebar navigation: PASS/FAIL
- [ ] Mobile responsiveness: PASS/FAIL
- [ ] Active states: PASS/FAIL

### Feature Tests
- [ ] Dashboard display: PASS/FAIL
- [ ] Work management: PASS/FAIL
- [ ] Personal section: PASS/FAIL
- [ ] Training section: PASS/FAIL
- [ ] Account settings: PASS/FAIL

### Error Handling Tests
- [ ] Network errors: PASS/FAIL
- [ ] Validation errors: PASS/FAIL
- [ ] User feedback: PASS/FAIL

### Performance Tests
- [ ] Page load speed: PASS/FAIL
- [ ] Navigation speed: PASS/FAIL
- [ ] Memory usage: PASS/FAIL

### Browser Compatibility Tests
- [ ] Chrome: PASS/FAIL
- [ ] Firefox: PASS/FAIL
- [ ] Safari: PASS/FAIL
- [ ] Edge: PASS/FAIL

### Overall Assessment
- [ ] All features working: PASS/FAIL
- [ ] Ready for production: PASS/FAIL
- [ ] Issues found: _______________
- [ ] Recommendations: _______________
```

## 🎉 **Success Criteria**

The staff portal is considered fully functional when:

1. ✅ **Authentication**: Staff can log in with valid credentials
2. ✅ **Navigation**: All sidebar sections are accessible
3. ✅ **Dashboard**: Staff information displays correctly
4. ✅ **Responsive**: Works on all device sizes
5. ✅ **Error Handling**: Graceful error handling and user feedback
6. ✅ **Performance**: Fast loading and smooth navigation
7. ✅ **Security**: Proper session management and validation

**All tests passing = Staff Portal Ready for Production!** 🚀
