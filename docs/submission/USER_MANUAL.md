# Customer & User Operations Manual
## COSTUME STORE — Traditional Indian Ethnic Wear E-Commerce Platform

---

### Purpose of this Manual
This guide provides an end-to-end walkthrough of the customer shopping journey on the Costume Store platform. It outlines how shoppers browse authentic Indian garments, evaluate product details, select sizes and colours, utilize discount coupons, and complete Cash on Delivery checkout.

---

## 1. Navigating the Storefront

### 1.1 Homepage Overview
When you visit the Costume Store homepage (`http://127.0.0.1:5000/`), you are presented with:
- **Hero Banner**: Highlighting traditional Indian craftsmanship and current festive collections.
- **Top Navigation Bar**: Direct links to primary ethnic wear categories:
  - **Women's Ethnic Wear** (Sarees, Lehengas, Anarkalis)
  - **Men's Traditional Attire** (Sherwanis, Kurta Pajama, Nehru Jackets, Dhoti Sets)
  - **Kids' Ethnic Costumes** (Boys' & Girls' festive attire)
  - **Festival & Cultural Costumes** (Navratri Chaniya Choli, Dance Costumes, Diwali Outfits)
- **Quick Links**: Search bar, Cart indicator with live item badge, and Customer Login/Register access.
- **Featured Garments Carousel**: Showcasing trending attire with live pricing in INR (₹).

*(Screenshot Reference: `docs/submission/screenshots/01_homepage.png`)*

---

## 2. Browsing and Filtering Collections

### 2.1 Category Exploration
Clicking any category link on the navigation bar opens the dedicated collection view:
- **Women's Collection** (`/category/women`): Displays all 9 authentic women's garments including Kanchipuram Silk Sarees, Banarasi Silk Sarees, Designer Georgette Sarees, and Heavy Bridal Lehengas.
- **Men's Collection** (`/category/men`): Displays all 7 traditional Men's garments including Royal Silk Sherwanis, Kurta Pajama Sets, Nehru Jacket Sets, and Jodhpuri Suits.
- **Kids' Collection** (`/category/kids`): Displays all 5 traditional festive garments sized specifically for children (Kurta Dhoti, Lehengas, Sherwanis, Pattu Pavadai, and Krishna Costume).
- **Festival & Cultural Costumes** (`/category/festival`): Displays all 5 specialized outfits for Navratri, Diwali, Onam, and traditional dance performances (Bharatanatyam, Kathak, Dandiya).

*(Screenshot References: `02_womens_collection.png`, `03_mens_collection.png`, `04_kids_collection.png`, `05_festival_collection.png`)*

### 2.2 Using Search and Dynamic Filters
On the Shop page (`/shop`), you can narrow down products using the sidebar:
- **Search Query**: Type keywords such as "Silk", "Bridal", "Navratri", or "Kurta".
- **Price Range Filter**: Adjust sliders or presets to match your budget.
- **Fabric Filter**: Filter specifically for Pure Silk, Georgette, Cotton, Brocade, or Velvet.
- **Sorting Options**: Sort by "Price: Low to High", "Price: High to Low", "Newest Arrivals", or "Featured".

*(Screenshot Reference: `06_search_and_filter.png`)*

---

## 3. Garment Details and Variant Selection

### 3.1 Product Detail View
Clicking on any product card opens the comprehensive Product Detail Page (e.g., `/product/kanchipuram-silk-saree-01`). Here you will find:
- **High-Resolution Photography**: Showing detailed weaving and zari borders.
- **Garment Specifications**: Fabric composition, care instructions (e.g., Dry Clean Only), occasion type, and craft authenticity.
- **Size Selection**: Dropdown or buttons for choosing sizes (e.g., Free Size, S, M, L, XL, XXL).
- **Colour Selection**: Choosing specific authentic colours (e.g., Temple Red & Gold, Royal Blue, Forest Green).
- **Stock Availability Badge**: Live indicator showing in-stock status or low-stock alerts.

*(Screenshot Reference: `07_product_detail.png`)*

### 3.2 Adding to Cart
1. Select your desired **Size** and **Colour**.
2. Select your desired **Quantity** (default: 1).
3. Click the **"Add to Cart"** button.
4. A notification banner confirms that the item has been added, and the cart icon updates immediately.

---

## 4. Shopping Cart Management

### 4.1 Reviewing Your Cart
Navigate to the Cart page (`/cart`) to review selected garments:
- **Item Details**: Displays garment title, selected size, colour, unit price, quantity, and subtotal.
- **Quantity Adjustments**: Use `+` and `-` controls to increase or decrease item quantities within available stock limits.
- **Item Removal**: Click the trash icon to remove an item from your cart.
- **Delivery Calculation**:
  - Orders of ₹1,999 or more automatically qualify for **FREE Delivery**.
  - Orders under ₹1,999 incur a standard delivery charge of ₹99.

### 4.2 Applying Promotional Discount Coupons
In the "Apply Coupon" section of the cart summary:
1. Enter a valid promotional code (e.g., `WELCOME10` for 10% off).
2. Click **"Apply"**.
3. The cart re-calculates the net total instantly, showing the exact discount amount deducted.

*(Screenshot Reference: `08_shopping_cart.png`)*

---

## 5. Checkout & Order Placement

### 5.1 Delivery Information Entry
Click **"Proceed to Checkout"** (`/checkout`) to complete your purchase:
1. Enter your **Full Name**, **Email Address**, and **Contact Phone Number**.
2. Enter your complete **Delivery Address**, including City, State, and Postal Code (PIN code).
3. Review the order item summary and final billing amount.

### 5.2 Payment Method Selection
1. **Cash on Delivery (COD)**:
   - Select the Cash on Delivery option.
   - No advance payment or card details are required.
   - Payment is collected in cash or UPI by the courier upon package delivery.
2. **Online Payment (Razorpay)**:
   - Available when Razorpay payment gateway mode is enabled.
   - Supports Credit/Debit Cards, UPI (Google Pay, PhonePe, Paytm), and Net Banking.

*(Screenshot Reference: `09_checkout_form.png`)*

### 5.3 Confirming the Order
1. Click **"Place Order via Cash on Delivery"**.
2. The application validates inventory, atomically decrements variant stock, clears your cart, and displays the **Order Confirmation Screen**.

*(Screenshot Reference: `10_order_confirmation.png`)*

---

## 6. Order Tracking & Customer Profile

### 6.1 Order Confirmation Details
The confirmation screen displays:
- Unique Order Reference Number (e.g., `ORD-20261115-XXXX`).
- Estimated Delivery Date.
- Complete shipping address.
- Itemized cost breakdown (Subtotal, Applied Discount, Delivery Fee, Total).
- Current fulfillment status (`Pending` -> `Confirmed` -> `Shipped` -> `Delivered`).

### 6.2 Customer Account History
Registered customers can log into their account at `/login` to view past orders, download invoices, update saved delivery addresses, and leave reviews on purchased costumes.

*(Screenshot Reference: `11_user_login.png`)*

---

## 7. Account Management, Password Reset & Self-Service Deletion

### 7.1 Customer Registration & Profile Rules
- **Name Validation**: The registration system requires a valid full name in English letters only (`^[A-Za-z\s\.\'\-]+$`, 2 to 100 characters). Numeric digits or special symbols are disallowed.
- **Indian Contact & Location Verification**: Requires a 10-digit Indian mobile number (starting with 6, 7, 8, or 9), a 6-digit PIN code, and selection of an authentic Indian State/UT and District from the built-in 36-state administrative directory.
- **Strong Password**: Requires at least 8 characters including uppercase, lowercase, numeric digits, and special symbols.

### 7.2 Forgot Password & Password Reset
1. Click **"Forgot Password?"** on the Sign In page or navigate to `/forgot-password`.
2. Enter your registered email address and submit.
3. If an account is registered with that email, a secure reset link with a 256-bit token is sent to your inbox (valid for 15 minutes).
4. Click the link to open the **Reset Password** screen (`/reset-password/<token>`).
5. Enter and confirm your new secure password. Your account is updated instantly.

### 7.3 Self-Service Account Deletion via Email OTP
Customers have full self-service control to permanently delete their account:
1. Log into your customer account and navigate to **My Account** (`/profile`).
2. Scroll to the **"Delete My Account"** card at the bottom of the page.
3. Click **"Request Deletion OTP"**. A 6-digit numeric verification code is generated and dispatched to your registered email address.
4. Retrieve the code from your email (valid for 5 minutes). Note that a 60-second cooldown applies before another code can be requested. If the mail service encounters a delivery error, the challenge is immediately purged and an informative error is displayed so no unrevealed valid code exists.
5. Enter the 6-digit code into the verification input and click **"Permanently Delete Account"**.
6. The system verifies the code, permanently deletes your user profile, saved addresses, wishlists, reviews, and active session, and redirects to the homepage.
7. **Statutory Order Retention**: Past orders and financial transaction logs are retained anonymously (`customer_id = NULL`) to comply with legal, tax, and accounting retention requirements.

---

## 8. Order Notifications & Live Courier Tracking

### 8.1 Automated Email Notifications
When the store's SMTP email service is enabled, you receive automated, branded notifications at each stage of fulfillment:
- **Order Placed**: Sent immediately upon placing an order via Cash on Delivery or Razorpay.
- **Payment Confirmed**: Sent once Razorpay payment is verified with transaction reference.
- **Order Shipped**: Sent when the package leaves the warehouse, containing courier name, tracking number, and direct tracking link.
- **Out for Delivery**: Sent on the morning of delivery.
- **Order Delivered**: Sent upon successful package delivery and receipt.

### 8.2 Real-Time Online Tracking
At any time, you can open **My Orders** (`/orders`) and click **"Track & View"** on any active order:
- View the visual 6-stage fulfillment timeline (Pending -> Confirmed -> Processing -> Shipped -> Out for Delivery -> Delivered).
- If dispatched, inspect the **Courier Partner Name** and **Tracking / AWB Number**.
- Click the **"Live Tracking"** button to jump directly to the courier's tracking website in a new tab.
