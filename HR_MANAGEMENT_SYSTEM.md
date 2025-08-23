# HR Management System Integration

This document explains the comprehensive Human Resources Management System that has been integrated into your restaurant management application.

## 🎯 **Overview**

The HR Management System provides a full-featured solution for managing your restaurant's human resources, including employee records, payroll, leave management, training, and performance reviews.

## 🚀 **Features**

### **1. Employee Management**
- **Complete Employee Profiles**: Store comprehensive employee information including personal details, contact information, employment history, and emergency contacts
- **Department & Position Management**: Organize employees by departments and positions with salary ranges
- **Employee Status Tracking**: Track employment status (active, inactive, terminated, on leave, probation)
- **Document Management**: Upload and manage employee documents (contracts, certificates, ID proofs)
- **Search & Filtering**: Advanced search and filtering capabilities

### **2. Payroll Management**
- **Monthly Payroll Processing**: Create and manage monthly payroll records
- **Salary Components**: Handle basic salary, allowances, and deductions
- **Payment Tracking**: Track payment status and payment dates
- **Bulk Operations**: Bulk payroll creation for multiple employees
- **Monthly Reports**: Generate comprehensive payroll summaries

### **3. Leave Management**
- **Leave Requests**: Employees can submit leave requests with detailed reasons
- **Multiple Leave Types**: Support for annual leave, sick leave, personal leave, maternity/paternity leave, etc.
- **Approval Workflow**: Managers can approve or reject leave requests with comments
- **Leave Balance Tracking**: Track leave balances and usage patterns
- **Leave Statistics**: Generate reports on leave patterns and trends

### **4. Training Management**
- **Training Programs**: Create and manage training programs for skill development
- **Training Types**: Support for onboarding, skill development, compliance, leadership, and technical training
- **Enrollment Management**: Manage employee enrollments in training programs
- **Certification Tracking**: Issue and track training certificates
- **Training Calendar**: View upcoming and ongoing training programs

### **5. Performance Management**
- **Performance Reviews**: Conduct regular performance evaluations
- **Rating System**: 1-5 scale rating system for performance assessment
- **Goal Setting**: Set and track employee goals and objectives
- **Review Scheduling**: Schedule regular performance reviews
- **Performance Analytics**: Track performance trends and identify top performers

### **6. HR Analytics & Reporting**
- **Dashboard Overview**: Real-time HR metrics and KPIs
- **Department Statistics**: Analyze workforce distribution across departments
- **Salary Analytics**: Track salary trends and budget allocation
- **Leave Analytics**: Monitor leave patterns and approval rates
- **Performance Metrics**: Analyze overall team performance

## 🏗 **Technical Architecture**

### **Backend (Django)**

#### **Models**
- `HRDepartment`: Organizational departments
- `HRPosition`: Job positions with salary ranges
- `Employee`: Comprehensive employee profiles
- `EmployeeDocument`: Document management
- `Payroll`: Monthly payroll records
- `LeaveRequest`: Leave management
- `PerformanceReview`: Performance evaluations
- `Training`: Training programs
- `TrainingEnrollment`: Training participation

#### **API Endpoints**
All endpoints follow RESTful conventions with full CRUD operations:

```
/api/hr-departments/          - Department management
/api/hr-positions/            - Position management
/api/employees/               - Employee management
/api/employee-documents/      - Document management
/api/payrolls/                - Payroll management
/api/leave-requests/          - Leave management
/api/performance-reviews/     - Performance management
/api/trainings/               - Training management
/api/training-enrollments/    - Training enrollment
```

#### **Key Features**
- **Advanced Filtering**: Django-filter integration for complex queries
- **Search Functionality**: Full-text search across relevant fields
- **File Upload Support**: Handle document and certificate uploads
- **Bulk Operations**: Support for bulk data operations
- **Data Validation**: Comprehensive validation for all data inputs

### **Frontend (React + TypeScript)**

#### **Components**
- `HRManagement.tsx`: Main HR dashboard with overview and navigation
- `EmployeeManagement.tsx`: Complete employee management interface
- Additional components for payroll, leave, training, and performance management

#### **Design System**
- **Tailwind CSS**: Utility-first CSS framework for consistent styling
- **CSS Variables**: Centralized color scheme using `app.css` variables
- **Dark Theme**: Modern dark theme with red accent colors
- **Responsive Design**: Mobile-first responsive design
- **Heroicons**: Consistent iconography throughout the interface

#### **User Experience**
- **Intuitive Navigation**: Tab-based navigation for different HR modules
- **Advanced Search**: Real-time search and filtering capabilities
- **Modal Dialogs**: Clean modal interfaces for adding/editing records
- **Data Tables**: Sortable and filterable data tables
- **Loading States**: Proper loading indicators for better UX

## 📱 **User Interface**

### **HR Dashboard**
- **Statistics Cards**: Display key HR metrics (total employees, active employees, pending leaves, etc.)
- **Recent Activity**: Show recent employee additions and updates
- **Quick Actions**: Easy access to common HR tasks
- **Visual Analytics**: Charts and graphs for HR insights

### **Employee Management**
- **Employee List**: Comprehensive table view with search and filters
- **Employee Profiles**: Detailed employee information with tabs for different sections
- **Add/Edit Forms**: User-friendly forms with validation
- **Document Upload**: Drag-and-drop document upload interface

### **Mobile Responsive**
- **Mobile-First Design**: Optimized for mobile devices
- **Touch-Friendly**: Large touch targets and gestures
- **Adaptive Layout**: Layout adapts to different screen sizes
- **Offline Capability**: Basic offline viewing capabilities

## 🔐 **Security & Permissions**

### **Access Control**
- **Role-Based Access**: Only superusers and cafe managers can access HR features
- **Data Privacy**: Sensitive employee data is protected
- **File Upload Security**: Secure file upload with type validation
- **API Authentication**: Token-based authentication for API access

### **Data Protection**
- **Input Validation**: Comprehensive validation on both frontend and backend
- **SQL Injection Protection**: Django ORM provides built-in protection
- **XSS Prevention**: React's built-in XSS protection
- **CSRF Protection**: Django CSRF middleware protection

## 🚀 **Getting Started**

### **1. Access HR Management**
- Login as a superuser or cafe manager
- Navigate to the "Human Resources" section in the sidebar
- Choose from the available HR modules

### **2. Set Up Departments & Positions**
1. Go to "HR Overview" → Departments
2. Create departments (Kitchen, Service, Management, etc.)
3. Add positions within each department with salary ranges

### **3. Add Employees**
1. Navigate to "Employees" section
2. Click "Add Employee" button
3. Fill in the comprehensive employee form
4. Employee automatically gets a user account for system access

### **4. Manage Payroll**
1. Go to "Payroll" section
2. Create monthly payroll records
3. Set salary components (basic, allowances, deductions)
4. Track payment status and generate reports

### **5. Handle Leave Requests**
1. Employees submit leave requests through their portal
2. Managers review requests in "Leave Management"
3. Approve or reject with comments
4. Track leave balances and patterns

## 📊 **Sample Data**

The system comes with sample data including:
- **5 Departments**: Kitchen, Service, Management, Cleaning, Security
- **11 Positions**: Head Chef, Sous Chef, Restaurant Manager, Waiter, etc.
- **Sample Employees**: Realistic employee profiles with complete information

To reset or populate sample data:
```bash
python manage.py populate_hr_data --clear
```

## 🔧 **Configuration**

### **Environment Variables**
```bash
# Frontend (.env)
VITE_BACKEND_URL=http://localhost:8000
VITE_API_TIMEOUT=30000
```

### **Django Settings**
- Django REST Framework configured for HR API
- File upload settings for documents
- CORS settings for frontend integration
- Authentication and permissions configuration

## 🎨 **Customization**

### **Styling**
The HR system uses your existing design system:
- **CSS Variables**: Defined in `frontend/src/app.css`
- **Tailwind Config**: Uses your existing Tailwind configuration
- **Component Themes**: Consistent with your existing components

### **Adding New Features**
1. **Backend**: Add new models, serializers, and viewsets
2. **Frontend**: Create new components following existing patterns
3. **Navigation**: Update sidebar navigation with new routes
4. **Documentation**: Update this documentation

## 🐛 **Troubleshooting**

### **Common Issues**

1. **HR Menu Not Visible**
   - Ensure you're logged in as superuser or cafe manager
   - Check user permissions in Django admin

2. **API Errors**
   - Verify backend server is running
   - Check CORS configuration
   - Validate API endpoints are accessible

3. **File Upload Issues**
   - Check Django file upload settings
   - Ensure media directory has proper permissions
   - Verify file size limits

### **Development**
- **Backend Logs**: Check Django console for error messages
- **Frontend Logs**: Check browser console for React errors
- **API Testing**: Use Django REST Framework browsable API
- **Database**: Use Django admin for direct database access

## 📈 **Future Enhancements**

### **Planned Features**
- **Attendance Tracking**: Time tracking and attendance management
- **Shift Management**: Schedule and manage employee shifts
- **HR Reports**: Advanced reporting and analytics
- **Mobile App**: Dedicated mobile application
- **Integration**: Integration with external HR tools
- **Notifications**: Real-time notifications for HR events

### **API Extensions**
- **Webhook Support**: Webhook notifications for HR events
- **Third-party Integration**: APIs for external system integration
- **Advanced Analytics**: More detailed analytics and reporting
- **Bulk Operations**: Enhanced bulk operation capabilities

## 📞 **Support**

For technical support or feature requests:
1. Check the troubleshooting section above
2. Review the codebase documentation
3. Test with sample data to isolate issues
4. Check Django and React logs for detailed error information

---

**Congratulations!** You now have a comprehensive HR Management System integrated into your restaurant management application. The system is designed to grow with your business and can be customized to meet your specific needs.
