# Super Admin Login Guide

## Overview
Super admin uses the same login page as regular users. The system identifies super admins by the `is_super_admin` flag in the database.

## Step 1: Create Super Admin User

If you haven't created a super admin yet, you have two options:

### Option A: Using the Migration Command (Recommended)

Run the migration command with the `--create-super-admin` flag:

```bash
cd backend
python manage.py migrate_to_multi_tenant --create-super-admin
```

**Default Credentials:**
- **Phone:** `9999999999`
- **Password:** `admin123`

### Option B: Custom Super Admin Credentials

You can specify custom credentials:

```bash
cd backend
python manage.py migrate_to_multi_tenant \
  --create-super-admin \
  --super-admin-phone YOUR_PHONE \
  --super-admin-password YOUR_PASSWORD
```

### Option C: Using Django Shell

If you prefer to create it manually:

```bash
cd backend
python manage.py shell
```

Then in the shell:

```python
from cafe.models import User

# Create super admin
super_admin = User.objects.create_user(
    phone='9999999999',
    password='admin123',
    is_super_admin=True,
    is_superuser=True,
    is_staff=True,
    first_name='Super',
    last_name='Admin'
)
print(f"Super admin created: {super_admin.phone}")
```

## Step 2: Login as Super Admin

1. **Navigate to the login page:**
   - Go to `http://localhost:5173/login` (or your frontend URL)

2. **Enter credentials:**
   - **Phone Number:** `9999999999` (or your custom phone)
   - **Password:** `admin123` (or your custom password)

3. **Click "Continue"**

4. **After login:**
   - You'll be redirected to the dashboard
   - If you're a super admin, you'll see:
     - "Super Admin" label in the header
     - Super Admin menu items in the sidebar:
       - Super Admin Dashboard
       - Manage Restaurants
     - Restaurant selector dropdown (if multiple restaurants exist)

## Step 3: Access Super Admin Features

After logging in as super admin, you can access:

1. **Super Admin Dashboard:**
   - URL: `/super-admin/dashboard`
   - View global statistics across all restaurants
   - See summary of all restaurants

2. **Restaurant Management:**
   - URL: `/super-admin/restaurants`
   - Create, edit, and delete restaurants
   - Manage restaurant settings

3. **Restaurant Selector:**
   - Available in the header
   - Switch between restaurants to view their data
   - Only visible to super admins

## Troubleshooting

### "Invalid credentials" error
- Make sure the super admin user exists in the database
- Verify the phone number and password are correct
- Check that `is_super_admin=True` in the database

### Can't see super admin menu items
- Verify the user has `is_super_admin=True` in the database
- Check browser console for errors
- Try logging out and logging back in

### Super admin user doesn't exist
- Run the migration command: `python manage.py migrate_to_multi_tenant --create-super-admin`
- Or create manually using Django shell (see Option C above)

### Check if super admin exists

```bash
cd backend
python manage.py shell
```

```python
from cafe.models import User

super_admins = User.objects.filter(is_super_admin=True)
for admin in super_admins:
    print(f"Phone: {admin.phone}, Name: {admin.first_name} {admin.last_name}")
```

## Security Notes

⚠️ **Important:** Change the default password after first login!

1. After logging in, go to your profile
2. Update your password to something secure
3. Consider using a strong password for production environments

## Quick Reference

| Item | Value |
|------|-------|
| Default Phone | `9999999999` |
| Default Password | `admin123` |
| Login URL | `/login` |
| Super Admin Dashboard | `/super-admin/dashboard` |
| Restaurant Management | `/super-admin/restaurants` |

