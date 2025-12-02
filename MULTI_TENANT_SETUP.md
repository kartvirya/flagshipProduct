# Multi-Tenant Restaurant System Setup Guide

## Overview

The system has been successfully transformed into a multi-tenant platform supporting multiple restaurants/hotels with complete data isolation. Each restaurant operates independently with its own tables, rooms, menu items, orders, staff, and HR data.

## Architecture

### Three-Level Admin Hierarchy

1. **Super Admin** - Can manage all restaurants, view cross-restaurant analytics
2. **Restaurant Admin** - Manages a specific restaurant (maps to `cafe_manager` users)
3. **Staff** - Employees of a specific restaurant with limited access

### Data Isolation

- All tenant-scoped models have a `restaurant` ForeignKey
- Data is automatically filtered by restaurant context
- Super admin can access all restaurants via query parameters
- Complete isolation between restaurants

## Setup Instructions

### 1. Run Database Migrations

```bash
cd backend
python manage.py migrate
```

### 2. Migrate Existing Data

Run the data migration command to assign all existing data to a default restaurant:

```bash
python manage.py migrate_to_multi_tenant \
  --restaurant-name "Default Restaurant" \
  --restaurant-slug "default" \
  --create-super-admin \
  --super-admin-phone "9999999999" \
  --super-admin-password "admin123"
```

This will:
- Create a default restaurant
- Assign all existing data to it
- Create a super admin user (phone: 9999999999, password: admin123)
- Update existing cafe managers to restaurant admins

### 3. Create Additional Restaurants

As a super admin, you can create restaurants via:
- Django Admin: `/admin/cafe/restaurant/`
- API: `POST /api/restaurants/`
- Frontend: `/manage-restaurants` page

### 4. Assign Restaurant Admins

1. Create a user with `cafe_manager=True` or assign `restaurant` FK
2. Or update existing user: Set `restaurant` field to the desired restaurant

## URL Structure

### Customer-Facing URLs

- **With Restaurant Slug**: `/r/{restaurant-slug}/?table={table_unique_id}`
- **Without Slug (Legacy)**: `/?table={table_unique_id}` (uses default restaurant)

### Admin URLs

- Super Admin Dashboard: `/super-admin`
- Restaurant Management: `/manage-restaurants`
- Regular admin routes remain the same (restaurant context from selector)

## API Usage

### Restaurant Context

Restaurant context can be provided via:

1. **Query Parameters**:
   - `?restaurant_id=X` (for super admin)
   - `?restaurant_slug=slug`

2. **Headers**:
   - `X-Restaurant-Id: X`
   - `X-Restaurant-Slug: slug`

3. **Session**: Automatically set for restaurant admins

4. **User's Restaurant**: Restaurant admins automatically use their assigned restaurant

### Example API Calls

```bash
# Get menu items for a specific restaurant (super admin)
GET /api/menu/?restaurant_slug=restaurant1

# Get tables for current restaurant context
GET /api/tables/

# Create a new restaurant (super admin only)
POST /api/restaurants/
{
  "name": "New Restaurant",
  "slug": "new-restaurant",
  "address": "123 Main St",
  "phone": "1234567890",
  "email": "info@restaurant.com"
}
```

## Frontend Usage

### Restaurant Context

The `RestaurantContext` automatically:
- Extracts restaurant slug from URL (`/r/:restaurantSlug`)
- Loads restaurant from localStorage
- Sets API context for all requests

### Restaurant Selector

Super admins see a restaurant selector in the header to switch between restaurants.

### Component Updates

Components automatically use restaurant context:
- `Menu` - Filters menu items by restaurant
- `MenuManagement` - Manages menu for current restaurant
- `TableManagement` - Manages tables for current restaurant
- All other components respect restaurant context

## Key Features

### 1. Complete Data Isolation

- Each restaurant has its own:
  - Tables and Rooms
  - Menu Items
  - Orders and Bills
  - Staff and HR data
  - Floors and Departments

### 2. QR Code Generation

QR codes now include restaurant slug:
- Table QR: `{FRONTEND_URL}/r/{restaurant-slug}/?table={table_unique_id}`
- Room QR: `{FRONTEND_URL}/r/{restaurant-slug}/?room={room_unique_id}`

### 3. Super Admin Dashboard

Access at `/super-admin`:
- View all restaurants
- Cross-restaurant analytics
- Total revenue, orders across all restaurants
- Restaurant-specific statistics

### 4. Restaurant Management

Access at `/manage-restaurants`:
- Create new restaurants
- Edit restaurant details
- Activate/deactivate restaurants
- View restaurant statistics

## Database Schema

### Restaurant Model

```python
Restaurant
- id
- name
- slug (unique, for URLs)
- address, phone, email
- is_active
- subscription_status
- settings (JSONField)
- created_at, updated_at
```

### Updated Models

All tenant-scoped models now have:
- `restaurant` ForeignKey (nullable for migration)
- Updated unique constraints (scoped to restaurant)
- Restaurant-aware `__str__` methods

## Migration Notes

- Restaurant fields are nullable initially to allow migration
- Existing data is assigned to default restaurant
- QR codes are regenerated with restaurant slugs
- Unique constraints updated to be restaurant-scoped

## Testing

1. **Create Test Restaurants**:
   ```bash
   python manage.py shell
   >>> from cafe.models import Restaurant
   >>> r1 = Restaurant.objects.create(name="Restaurant 1", slug="rest1")
   >>> r2 = Restaurant.objects.create(name="Restaurant 2", slug="rest2")
   ```

2. **Test Data Isolation**:
   - Create tables/menu items for different restaurants
   - Verify they don't appear in each other's lists

3. **Test Super Admin**:
   - Login as super admin
   - Access `/super-admin` dashboard
   - Switch between restaurants using selector

4. **Test QR Codes**:
   - Generate QR codes for tables/rooms
   - Verify URLs include restaurant slug
   - Test scanning redirects to correct restaurant

## Troubleshooting

### Issue: "Restaurant context is required"

**Solution**: Ensure:
- Restaurant is set in URL (`/r/{slug}`)
- User has `restaurant` FK assigned (for restaurant admins)
- Super admin provides `?restaurant_id=X` parameter

### Issue: Data not showing

**Solution**: Check:
- Restaurant context is set correctly
- Data belongs to the selected restaurant
- User has proper permissions

### Issue: QR codes not working

**Solution**: 
- Regenerate QR codes after assigning restaurant
- Verify restaurant slug is correct
- Check FRONTEND_URL in settings

## Future Enhancements

- Subdomain support (restaurant1.digitalqr.com)
- Multi-restaurant customer accounts
- Restaurant subscription/billing
- Restaurant-specific themes/branding
- API rate limiting per restaurant
- Restaurant-level feature flags

