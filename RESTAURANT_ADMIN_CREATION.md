# Restaurant Admin Account Creation

## Overview
When creating a new restaurant from the Super Admin dashboard, you can now automatically create a restaurant admin account. This allows the restaurant admin to immediately login and manage their restaurant.

## How It Works

### Creating a Restaurant with Admin Account

1. **Navigate to Restaurant Management:**
   - Login as Super Admin
   - Go to `/super-admin/restaurants` or click "Manage Restaurants" in the sidebar

2. **Click "Add Restaurant"**

3. **Fill in Restaurant Details:**
   - Restaurant Name (required)
   - Slug (required) - unique URL identifier
   - Address (optional)
   - Phone (optional)
   - Email (optional)

4. **Fill in Restaurant Admin Account Details:**
   - **Admin First Name** (optional)
   - **Admin Last Name** (optional)
   - **Admin Phone Number** (required) - This will be used to login
   - **Admin Password** (required) - Password for the admin account

5. **Click "Create"**

6. **After Creation:**
   - The restaurant is created
   - A restaurant admin user account is automatically created
   - The admin can immediately login using:
     - Phone: The admin phone number you provided
     - Password: The admin password you provided

## Admin Account Details

### Permissions
The created restaurant admin account has:
- `cafe_manager = True` - Restaurant admin privileges
- `is_staff = True` - Access to admin panel
- `restaurant` - Linked to the created restaurant

### Login
The restaurant admin can login using:
- **URL:** `/login` (same login page as regular users)
- **Phone:** The admin phone number provided during creation
- **Password:** The admin password provided during creation

### Access
After login, the restaurant admin can:
- Access the dashboard (`/dashboard`)
- Manage tables, rooms, floors
- Manage menu items
- View orders and bills
- Manage staff and HR
- All features scoped to their restaurant only

## Important Notes

### Phone Number Uniqueness
- If a user with the provided phone number already exists:
  - The existing user will be updated to be the restaurant admin
  - Their password will be updated to the new password
  - They will be linked to the new restaurant
- **Exception:** If the phone belongs to a super admin, the creation will fail with an error

### Password Security
⚠️ **Important:** The password is sent in plain text during creation. After first login, the restaurant admin should:
1. Change their password to something secure
2. Use a strong password for production environments

### Editing Restaurants
- When editing an existing restaurant, admin account fields are **not shown**
- To change restaurant admin credentials, you can:
  1. Create a new admin user manually
  2. Update the existing admin user's password via Django admin or shell

## Backend Implementation

### API Endpoint
- **POST** `/api/restaurants/`
- **Request Body:**
```json
{
  "name": "Restaurant Name",
  "slug": "restaurant-slug",
  "address": "123 Main St",
  "phone": "123-456-7890",
  "email": "info@restaurant.com",
  "is_active": true,
  "admin_phone": "9876543210",
  "admin_password": "securepassword",
  "admin_first_name": "John",
  "admin_last_name": "Doe"
}
```

### Response
```json
{
  "id": 1,
  "name": "Restaurant Name",
  "slug": "restaurant-slug",
  ...
  "admin_created": true,
  "admin_phone": "9876543210"
}
```

## Troubleshooting

### "Admin password is required" error
- Make sure both `admin_phone` and `admin_password` are provided when creating a restaurant

### "Phone belongs to a super admin" error
- The phone number you're trying to use is already assigned to a super admin
- Use a different phone number for the restaurant admin

### "Failed to create restaurant admin" error
- Check that the phone number is valid (10 digits)
- Ensure the phone number format is correct
- Check server logs for detailed error messages

### Admin can't login after creation
- Verify the phone number and password are correct
- Check that the user was created: `User.objects.filter(phone='ADMIN_PHONE')`
- Verify `cafe_manager=True` and `restaurant` is set

## Example Workflow

1. **Super Admin creates restaurant:**
   ```
   Restaurant Name: "Pizza Palace"
   Slug: "pizza-palace"
   Admin Phone: "9876543210"
   Admin Password: "pizza123"
   ```

2. **Restaurant Admin logs in:**
   - Go to `/login`
   - Phone: `9876543210`
   - Password: `pizza123`

3. **Restaurant Admin accesses dashboard:**
   - Can now manage Pizza Palace restaurant
   - All data is scoped to Pizza Palace only

## Security Recommendations

1. **Use Strong Passwords:** Require restaurant admins to use strong passwords
2. **Change Default Passwords:** Encourage admins to change passwords after first login
3. **Phone Verification:** Consider adding phone verification for admin accounts
4. **Two-Factor Authentication:** Consider adding 2FA for admin accounts in the future

