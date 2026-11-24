# Database Design & Architecture Documentation
## COSTUME STORE — Traditional Indian Ethnic Wear E-Commerce Platform

---

### Document Information
- **Database Engine**: SQLite 3.35+ (Embedded Relational Database)
- **Active Database File**: `instance/costume_store.db`
- **ORM Mapping**: SQLAlchemy 2.0 / Flask-SQLAlchemy 3.1.1
- **Schema Version**: 2.2 (Verified Production Baseline)
- **Foreign Key Support**: Enforced (`PRAGMA foreign_keys = ON`)

---

## 1. Architectural Overview & Design Principles

The database layer of the Costume Store application implements an ACID-compliant relational schema structured to balance normalization (up to 3NF) with high-efficiency read operations typical of e-commerce storefronts.

### Core Architectural Decisions:
1. **Catalog Taxonomy (32 Total Categories)**:
   - **4 Active Public Root Categories**:
     1. `Women's Collection` (`id: 1, slug: women`, 9 products)
     2. `Men's Collection` (`id: 10, slug: men`, 7 products)
     3. `Kids' Collection` (`id: 17, slug: kids`, 5 products)
     4. `Festival & Dance` (`id: 23, slug: festival`, 5 products)
   - **4 Dormant Root Categories** (`is_visible_on_storefront = 0`, admin only):
     5. `Cosplay & Theatrical` (`id: 29, slug: cosplay-theatre`)
     6. `Fancy Dress & Party` (`id: 30, slug: fancy-dress`)
     7. `Accessories & Props` (`id: 31, slug: accessories`)
     8. `Special Occasion Costumes` (`id: 32, slug: special-costumes`)
   - **24 Structured Child Categories**: Linked via `parent_id` foreign keys to parent root categories.
2. **Product-Variant Separation**: Products represent master garment definitions, while variants represent physical inventory items with specific size, colour, SKU, stock quantity, and optional price adjustment.
3. **Cart & Order Integrity**: Orders snapshot garment prices, titles, sizes, and colours at checkout time into `order_item` records, safeguarding financial accounting against future price modifications or SKU changes.
4. **Auditability & Timestamping**: Critical entities maintain `created_at` and `updated_at` UTC timestamps.

---

## 2. Entity-Relationship Diagram (ERD)

```mermaid
erDiagram
    CATEGORY ||--o{ CATEGORY : "parent_id (subcategories)"
    CATEGORY ||--o{ COSTUME_PRODUCT : "categorizes"
    COSTUME_PRODUCT ||--o{ PRODUCT_VARIANT : "has variants"
    COSTUME_PRODUCT ||--o{ PRODUCT_IMAGE : "displays"
    COSTUME_PRODUCT ||--o{ PRODUCT_REVIEW : "receives"
    USER ||--o{ PRODUCT_REVIEW : "authors"
    USER ||--o{ ORDERS : "places"
    COUPON ||--o{ ORDERS : "applied to"
    ORDERS ||--o{ ORDER_ITEM : "contains"
    PRODUCT_VARIANT ||--o{ ORDER_ITEM : "ordered variant"
    ORDERS ||--o{ PAYMENT_TRANSACTION : "settled by"
    ORDERS ||--o{ ORDER_STATUS_LOG : "tracked by"
    USER ||--o{ OTP_TOKEN : "receives"

    CATEGORY {
        int id PK
        string name
        string slug UK
        string description
        string image_url
        int parent_id FK
        boolean is_active
        boolean is_visible_on_storefront
        int display_order
        datetime created_at
    }

    COSTUME_PRODUCT {
        int id PK
        string name
        string slug UK
        string description
        float base_price
        string sku UK
        string fabric
        string occasion
        string gender
        int category_id FK
        boolean is_active
        boolean is_featured
        datetime created_at
        datetime updated_at
    }

    PRODUCT_VARIANT {
        int id PK
        int product_id FK
        string size
        string colour
        string sku UK
        int stock_quantity
        float price_adjustment
        boolean is_active
    }

    PRODUCT_IMAGE {
        int id PK
        int product_id FK
        string image_url
        string alt_text
        boolean is_primary
        int display_order
    }

    USER {
        int id PK
        string email UK
        string password_hash
        string name
        string phone
        string address
        string city
        string postal_code
        boolean is_admin
        boolean is_active
        datetime created_at
    }

    ORDERS {
        int id PK
        string order_number UK
        int customer_id FK
        string full_name
        string email
        string phone
        string shipping_address
        string city
        string state
        string pincode
        float subtotal
        float discount_amount
        string coupon_code
        float delivery_fee
        float total_amount
        string payment_method
        string payment_status
        string order_status
        string tracking_number
        string notes
        datetime created_at
    }

    ORDER_ITEM {
        int id PK
        int order_id FK
        int product_id FK
        int variant_id FK
        string product_name
        string size
        string colour
        float unit_price
        int quantity
        float total_price
        string image_url
    }

    PAYMENT_TRANSACTION {
        int id PK
        int order_id FK
        string gateway
        string transaction_id
        string razorpay_order_id
        string razorpay_payment_id
        string razorpay_signature
        float amount
        string status
        datetime created_at
    }

    COUPON {
        int id PK
        string code UK
        string discount_type
        float discount_value
        float min_order_amount
        int max_uses
        int times_used
        boolean is_active
        datetime valid_from
        datetime valid_until
    }

    PRODUCT_REVIEW {
        int id PK
        int product_id FK
        int user_id FK
        int rating
        string title
        string comment
        boolean is_approved
        datetime created_at
    }

    STORE_SETTING {
        int id PK
        string key UK
        string value
        string description
        string data_type
    }

    ORDER_STATUS_LOG {
        int id PK
        int order_id FK
        string status
        string notes
        string courier_name
        string tracking_number
        string tracking_url
        boolean customer_notified
        text notification_error
        datetime notified_at
        datetime created_at
    }

    OTP_TOKEN {
        int id PK
        int user_id FK
        string email
        string token_type
        string otp_hash
        int attempts
        int max_attempts
        boolean is_used
        datetime expires_at
        datetime created_at
    }
```

---

## 3. Data Dictionary: Table Specifications

### 3.1 `category` (Catalogue Categories)
Stores parent root categories and child subcategories.
| Column Name | Data Type | Constraints | Description |
|:---|:---|:---|:---|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique category identifier |
| `name` | VARCHAR(100) | NOT NULL | Display name (e.g., "Women's Collection") |
| `slug` | VARCHAR(120) | UNIQUE, NOT NULL, INDEXED | URL slug (`women`, `men`, `kids`, `festival`, etc.) |
| `description` | TEXT | NULLABLE | Detailed description of the category |
| `image_url` | VARCHAR(255) | NULLABLE | Header banner image path in `static/images/categories/` |
| `parent_id` | INTEGER | FOREIGN KEY (`category.id`), NULLABLE | Self-referential ID for hierarchy (NULL = root) |
| `is_active` | BOOLEAN | DEFAULT TRUE, NOT NULL | Active status flag |
| `is_visible_on_storefront` | BOOLEAN | DEFAULT TRUE, NOT NULL | Public storefront visibility (0 for dormant categories) |
| `display_order`| INTEGER | DEFAULT 0 | Sorting priority on navigation menus |
| `created_at` | DATETIME | DEFAULT UTC NOW | Record creation timestamp |

### 3.2 `costume_product` (Master Garment Catalogue)
Represents the core product catalog items. Exactly 26 approved traditional garments.
| Column Name | Data Type | Constraints | Description |
|:---|:---|:---|:---|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique product identifier |
| `name` | VARCHAR(200) | NOT NULL | Official product title from approved catalogue |
| `slug` | VARCHAR(220) | UNIQUE, NOT NULL, INDEXED | SEO-friendly URL slug |
| `description` | TEXT | NOT NULL | Detailed description, weave details & styling guide |
| `base_price` | FLOAT | NOT NULL | Base catalog price in INR (₹) |
| `sku` | VARCHAR(100) | UNIQUE, NOT NULL | Master Stock Keeping Unit |
| `fabric` | VARCHAR(100) | NULLABLE | Fabric material (e.g., "Pure Mulberry Silk", "Cotton") |
| `occasion` | VARCHAR(100) | NULLABLE | Target occasion (e.g., "Wedding", "Festival", "Classical Dance") |
| `gender` | VARCHAR(20) | NULLABLE | Demographic ("Women", "Men", "Kids", "Unisex") |
| `category_id` | INTEGER | FOREIGN KEY (`category.id`), NOT NULL | Associated primary category |
| `is_active` | BOOLEAN | DEFAULT TRUE, NOT NULL | Storefront active flag |
| `is_featured` | BOOLEAN | DEFAULT FALSE | Highlight flag for homepage carousel |
| `created_at` | DATETIME | DEFAULT UTC NOW | Creation timestamp |
| `updated_at` | DATETIME | DEFAULT UTC NOW | Last modified timestamp |

### 3.3 `product_variant` (Garment Sizes & Colours Inventory)
Stores 97 distinct physical inventory units with real-time stock counts.
| Column Name | Data Type | Constraints | Description |
|:---|:---|:---|:---|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique variant identifier |
| `product_id` | INTEGER | FOREIGN KEY (`costume_product.id`), NOT NULL | Parent product reference |
| `size` | VARCHAR(50) | NOT NULL | Garment size ("S", "M", "L", "XL", "Free Size", etc.) |
| `colour` | VARCHAR(50) | NOT NULL | Garment colour description |
| `sku` | VARCHAR(100) | UNIQUE, NOT NULL | Variant inventory SKU / barcode |
| `stock_quantity`| INTEGER | DEFAULT 0 | Available inventory units |
| `price_adjustment`| FLOAT | DEFAULT 0.0 | Incremental price offset from base price |
| `is_active` | BOOLEAN | DEFAULT TRUE | Variant active switch |

### 3.4 `product_image` (Product Visual Assets)
Links 26 approved photographs to master products.
| Column Name | Data Type | Constraints | Description |
|:---|:---|:---|:---|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique image record ID |
| `product_id` | INTEGER | FOREIGN KEY (`costume_product.id`), NOT NULL | Associated product |
| `image_url` | VARCHAR(255) | NOT NULL | Relative path in `static/images/products/<category>/` |
| `alt_text` | VARCHAR(255) | NULLABLE | Accessibility text |
| `is_primary` | BOOLEAN | DEFAULT FALSE | Primary thumbnail flag |
| `display_order`| INTEGER | DEFAULT 0 | Gallery ordering |

### 3.5 `user` (Customer & Administrator Accounts)
Stores user accounts with salted cryptographic password hashes.
| Column Name | Data Type | Constraints | Description |
|:---|:---|:---|:---|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique user identifier |
| `email` | VARCHAR(120) | UNIQUE, NOT NULL, INDEXED | Email address / login identifier |
| `password_hash`| VARCHAR(255) | NOT NULL | Werkzeug PBKDF2-HMAC-SHA256 password hash |
| `name` | VARCHAR(120) | NOT NULL | Full name of user |
| `phone` | VARCHAR(20) | NULLABLE | Contact telephone (optional, no fake defaults) |
| `address` | TEXT | NULLABLE | Default shipping street address |
| `city` | VARCHAR(100) | NULLABLE | Default shipping city |
| `postal_code`| VARCHAR(20) | NULLABLE | Default postal code |
| `is_admin` | BOOLEAN | DEFAULT FALSE, NOT NULL | Role flag (True = Administrator privileges) |
| `is_active` | BOOLEAN | DEFAULT TRUE, NOT NULL | Account standing flag |
| `created_at` | DATETIME | DEFAULT UTC NOW | Registration timestamp |

### 3.6 `order_status_log` (Fulfillment & Shipment Audit Trail)
Maintains an immutable historical record of every order status transition, courier update, tracking URL, customer email notification outcome, and delivery failure diagnostics.
| Column Name | Data Type | Constraints | Description |
|:---|:---|:---|:---|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique log entry identifier |
| `order_id` | INTEGER | FOREIGN KEY (`orders.id`), NOT NULL | Parent order reference |
| `status` | VARCHAR(50) | NOT NULL | Status transition (e.g., "Confirmed", "Shipped", "Delivered") |
| `notes` | TEXT | NULLABLE | Fulfillment notes or dispatch comments |
| `courier_name` | VARCHAR(100) | NULLABLE | Courier partner name (e.g., "Blue Dart", "Delhivery") |
| `tracking_number` | VARCHAR(100) | NULLABLE | Waybill or consignment tracking number |
| `tracking_url` | VARCHAR(300) | NULLABLE | Direct tracking link provided by courier |
| `customer_notified` | BOOLEAN | DEFAULT FALSE | Whether notification email was successfully accepted by SMTP |
| `notification_error` | TEXT | NULLABLE | Error message if notification delivery failed |
| `notified_at` | DATETIME | NULLABLE | Timestamp when customer was successfully notified |
| `created_at` | DATETIME | DEFAULT UTC NOW | Log entry timestamp |

### 3.7 `otp_token` (Security Verification Tokens)
Manages single-use, rate-limited tokens for customer account deletion and password resets using HMAC-SHA256 verification.
| Column Name | Data Type | Constraints | Description |
|:---|:---|:---|:---|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique token identifier |
| `user_id` | INTEGER | FOREIGN KEY (`user.id`), NULLABLE | Associated user account |
| `email` | VARCHAR(100) | NOT NULL, INDEXED | Target recipient email address |
| `token_type` | VARCHAR(30) | NOT NULL | Token purpose ("account_deletion", "password_reset") |
| `otp_hash` | VARCHAR(128) | NOT NULL | HMAC-SHA256 verifier with per-challenge salt and message binding in format `salt$digest` |
| `attempts` | INTEGER | DEFAULT 0 | Failed verification attempt counter |
| `max_attempts` | INTEGER | DEFAULT 3 | Threshold for automatic invalidation (max 3 for OTP) |
| `is_used` | BOOLEAN | DEFAULT FALSE | Single-use invalidation flag |
| `expires_at` | DATETIME | NOT NULL | Expiration timestamp (5 min for OTP, 15 min for reset) |
| `created_at` | DATETIME | DEFAULT UTC NOW | Dispatch timestamp (used for 60s cooldown checks) |

---

## 4. Current Database Baseline Metrics

As verified against the active local database `instance/costume_store.db`:
- **Total Master Products**: **26**
  - Women's Collection: **9**
  - Men's Collection: **7**
  - Kids' Collection: **5**
  - Festival & Dance: **5**
- **Total Product Variants**: **97**
- **Total Approved Product Images**: **26**
- **Total Categories**: **32** (4 active public root, 4 dormant root, 24 child subcategories).
- **Active Promotional Coupons**: **4** (`WELCOME10`, `FESTIVE15`, `TRADITIONAL20`, `FREESHIP`).
- **Store Settings**: **10**
- **Active Admin User**: 1 (`admin@costumestore.local` — initial seed whose ownership is established via `python scripts/create_admin.py`).
- **Customer Accounts & Order History**: Clean baseline (0 customers, 0 orders, 0 reviews).
