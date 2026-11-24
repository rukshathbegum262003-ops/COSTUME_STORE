# Store Administrator Operations Manual
## COSTUME STORE — Traditional Indian Ethnic Wear E-Commerce Platform

---

### Scope and Purpose
This document provides instructions for store managers and system administrators responsible for operating the Costume Store platform. It covers administrator account provisioning, dashboard analytics, product catalogue maintenance, inventory controls, order tracking and fulfillment, and general store settings.

---

## 1. Administrator Account Setup & Security

### 1.1 Secure Provisioning via Environment Variables (`.env`)
The platform synchronizes the primary administrator account automatically on application startup exclusively from `.env` environment variables. The legacy interactive script `scripts/create_admin.py` has been completely retired.

Configure the administrator credentials in your local `.env`:
```env
ADMIN_EMAIL=admin@localhost
ADMIN_NAME=Admin1
ADMIN_PASSWORD=Admin@123
```

#### Provisioning & Synchronization Rules:
1. **Automatic Provisioning on Startup**:
   - On application startup, `sync_admin_from_env()` reads `ADMIN_EMAIL`, `ADMIN_NAME`, and `ADMIN_PASSWORD` (or the deprecated `ADMIN_PASSWROD` spelling alias).
   - If no administrator exists in the database, it provisions exactly one primary administrator with `is_admin=True` and `is_verified=True`.
2. **Local Development Email Policy (`admin@localhost`)**:
   - In local development (`FLASK_ENV=development` or non-production), `admin@localhost` is explicitly permitted for convenience.
   - In production environments (`FLASK_ENV=production` or `RENDER=true`), a fully qualified email address with a domain dot is strictly enforced. Customer registration email validation remains strict and never permits localhost addresses.
3. **Updating Administrator Credentials**:
   - To update administrator details, simply update `ADMIN_NAME`, `ADMIN_EMAIL`, or `ADMIN_PASSWORD` in `.env`.
   - On the next startup, the application updates the existing administrator record in-place without creating duplicate accounts.
4. **Customer Elevation Protection**:
   - If the configured `ADMIN_EMAIL` matches an existing customer account (`is_admin=False`), the application strictly refuses promotion, logs a security conflict refusal, and leaves customer data unmodified.
5. **Password Cryptography**:
   - Passwords must meet 5 strict criteria: minimum 8 characters, uppercase, lowercase, digit, and special character (e.g. `Admin@123`).
   - Passwords are encrypted using Werkzeug's cryptographic hashing (`scrypt` / `pbkdf2:sha256`) with unique random salt. Plaintext passwords or password hashes are never logged.
6. **Account Reset & Data Preservation Policy**:
   - In an authorized account reset, all customer accounts, addresses, reviews, wishlists, and OTP tokens are purged.
   - Historical orders, order items, and payment transactions are strictly preserved with `customer_id` safely disassociated (`NULL`).
   - The approved 26-product Indian ethnic wear catalogue, 97 variants, 32 categories, 4 coupons, and store settings remain 100% intact.

---

## 2. Accessing the Administration Portal

1. Open your web browser and navigate to `http://127.0.0.1:5000/admin/login`.
2. Enter your provisioned administrator email and password.
3. Upon successful authentication, you will be redirected to the **Admin Dashboard** (`/admin/dashboard`).

*(Screenshot Reference: `docs/submission/screenshots/12_admin_dashboard.png`)*

---

## 3. Dashboard Analytics & Operations

The Admin Dashboard provides real-time business metrics:
- **Total Revenue**: Aggregate monetary value of confirmed/delivered customer orders.
- **Total Orders**: Count of all received customer purchases.
- **Active Products**: Count of published garments currently available on the storefront.
- **Customer Count**: Registered user base.
- **Low Stock Alerts**: Instant table of garment variants that have reached critically low stock levels (<= 5 units).
- **Recent Orders Table**: Live feed of the latest orders with customer name, items, payment status, and fulfillment stage.

---

## 4. Product & Inventory Management

### 4.1 Product Catalogue Overview (`/admin/products`)
Navigate to the **Products** section in the admin sidebar.
- View all 26 authentic Indian costume items.
- Filter products by category, gender (Women, Men, Kids, Unisex), or active status.
- Search products by title, SKU, or fabric material.

*(Screenshot Reference: `docs/submission/screenshots/13_admin_products.png`)*

### 4.2 Adding a New Garment
Click the **"Add New Product"** button:
1. **Basic Details**: Enter Product Name, Category, Fabric, Occasion, and Target Demographic.
2. **Pricing & SKU**: Enter Base Price (in ₹) and Master SKU code.
3. **Description**: Provide thorough garment description, styling notes, and care instructions (e.g., "Dry Clean Only").
4. **Primary Image**: Upload an approved high-resolution product photograph (`.jpg` or `.png`).
5. **Publish Status**: Check "Active" to make it visible on the storefront, or uncheck to save as draft.

### 4.3 Managing Garment Variants & Stock
Under any product in the list, click **"Manage Variants"**:
- **Size & Colour Options**: Define specific combinations (e.g., Size: "L", Colour: "Peacock Blue").
- **Stock Quantity**: Set exact inventory counts. When an order is placed on the storefront, this count decrements automatically.
- **Price Adjustment**: Set price variations for specific sizes (e.g., +₹200 for XXL).

---

## 5. Category & Navigation Management

### 5.1 Category Overview (`/admin/categories`)
Navigate to **Categories** in the admin sidebar.
- The storefront currently features 4 primary active root categories:
  1. `Women's Ethnic Wear` (`/category/women`)
  2. `Men's Traditional Attire` (`/category/men`)
  3. `Kids' Ethnic Costumes` (`/category/kids`)
  4. `Festival & Cultural Costumes` (`/category/festival`)
- 4 additional root categories remain safely dormant for seasonal launches (`Bridal & Wedding`, `Dance & Theatre`, `Accessories & Jewelry`, `Costumes on Sale`).
- 24 subcategories organize garments into specific styles (e.g., Silk Sarees, Sherwanis, Kurta Sets).

*(Screenshot Reference: `docs/submission/screenshots/14_admin_categories.png`)*

### 5.2 Toggling Storefront Visibility
To hide a seasonal category from customers without deleting its underlying products or historical orders:
1. Locate the category in the table.
2. Click the **"Toggle Visibility"** action button.
3. The category's `is_active` flag updates immediately. If customers attempt to navigate to a hidden category URL, the application gracefully redirects them or returns a 404 response.

---

## 6. Order Fulfillment & Tracking Workflow

### 6.1 Order List (`/admin/orders`)
Navigate to **Orders** in the admin sidebar.
- View all placed orders with Order Reference Number, Customer Name, Contact Phone, Order Total, Payment Method (`COD` or `Razorpay`), and Current Status.

*(Screenshot Reference: `docs/submission/screenshots/15_admin_orders.png`)*

### 6.2 Processing an Order & Dispatching Tracking Alerts
Click on any order to open its Order Details page (`/admin/orders/<id>`):
1. **Verify Customer Information**: Check the recipient name, delivery address, contact phone, and optional delivery notes.
2. **Fulfillment Controls**:
   - **Order Status Selection**: Choose from `Pending`, `Confirmed`, `Processing`, `Shipped`, `Out for Delivery`, `Delivered`, `Cancelled`, or `Returned`.
   - **Courier Partner Name**: Enter the shipping logistics partner (e.g., `Blue Dart`, `Delhivery`, `DTDC`, `India Post Speed Post`).
   - **Courier Tracking Number / AWB**: Enter the shipment airway bill number (e.g., `BLUEDART-882910`).
   - **Direct Tracking URL**: Enter the courier's web tracking link (e.g., `https://track.bluedart.com/track?awb=882910`).
   - **Status / Dispatch Notes**: Internal or customer-facing note describing the fulfillment action.
   - **Customer Email Notification Toggle**: Checked by default; automatically sends a responsive, branded HTML email to the customer with all courier details and a one-click tracking button.
3. **Status History, Audit Trail & Notification Retry**:
   - The order details page renders a real-time chronological audit trail of all previous transitions, timestamps, assigned couriers, tracking links, and customer notification status.
   - For every status update, the system logs whether the email was successfully accepted by SMTP (`Customer Notified: Yes` with delivery timestamp) or failed (`Customer Notified: No` with logged failure diagnostics).
   - If a notification fails to deliver (e.g., due to temporary network or mail-server outages), an administrative **"Resend Email"** button allows one-click retry for that specific historical status without modifying the underlying order state.
4. **Updating Payment for COD**:
   - For Cash on Delivery orders, once the courier confirms collection of cash/UPI, click **"Mark COD Payment as Collected"**.
   - Online Razorpay orders cannot be manually marked as Paid without cryptographic gateway confirmation.

---

## 7. Promotional Coupons & Discount Management

Navigate to **Coupons** (`/admin/coupons`):
- View active marketing vouchers (e.g., `WELCOME10`, `FESTIVE15`, `TRADITIONAL20`, `FREESHIP`).
- Create new promotional campaigns with:
  - Coupon Code (e.g., `DIWALI2026`)
  - Discount Type (`percentage` or `fixed_amount`)
  - Discount Value (e.g., 15% or ₹500)
  - Minimum Cart Subtotal requirement (e.g., ₹2,500)
  - Expiry Date and Maximum Redemption Limit

---

## 8. Store Settings Configuration

Navigate to **Settings** (`/admin/settings`):
- Update business name, customer care contact email, phone number, and physical store address.
- Adjust default delivery pricing (Default: ₹99) and free delivery threshold (Default: ₹1,999).
- Changes take effect immediately across all storefront calculations.
