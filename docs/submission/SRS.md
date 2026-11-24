# Software Requirements Specification (SRS)
## Traditional Indian Costume & Ethnic Wear E-Commerce Platform ("COSTUME STORE")

---

### Document Control
- **Document Version**: 2.0.0
- **Status**: Final / Submission Ready
- **Date**: November 2026
- **Standards Compliance**: IEEE Std 830-1998 (Recommended Practice for Software Requirements Specifications)
- **Target Platform**: Local Execution Environment (Windows, Python 3.11, Flask, SQLite)

---

## 1. Introduction

### 1.1 Purpose
This Software Requirements Specification (SRS) document provides a complete description of the requirements for the **Costume Store** web application. It specifies the system's operational environment, functional capabilities, non-functional requirements, data models, external interfaces, and security constraints for academic evaluation and software engineering review.

### 1.2 Scope of the Software
Costume Store is a specialized e-commerce platform dedicated exclusively to the **sale** of authentic traditional Indian ethnic attire and costumes across four primary active public categories (26 total products):
1. **Women's Collection (9 Products)**:
   - Kanchipuram Pure Silk Saree with Real Zari Border
   - Banarasi Zari Woven Katan Silk Saree
   - Pure Handloom Cotton Saree (Sambalpuri Ikat Weave)
   - Embroidered Designer Georgette Saree
   - Embroidered Designer Bridal Lehenga Choli Ensemble
   - Floor-Length Embroidered Anarkali Suit
   - Traditional Punjabi Salwar Kameez Suit
   - Chanderi Silk Churidar Suit with Dupatta
   - Traditional Pavadai Dhavani (South Indian Half Saree)
2. **Men's Collection (7 Products)**:
   - Royal Hand-Embroidered Groom Wedding Sherwani Set
   - Traditional Silk Kurta and Pyjama Set
   - South Indian Pure Silk Veshti and Shirt Set
   - Handloom Cotton Dhoti and Angavastram Set
   - Raw Silk Handcrafted Nehru Jacket (Bandi)
   - Royal Jodhpuri Bandhgala Wedding Suit
   - Modern Indo-Western Asymmetric Kurta Outfit
3. **Kids' Collection (5 Products)**:
   - Girls' Traditional Kanchipuram Pattu Pavadai
   - Girls' Festive Silk Lehenga Choli Set
   - Boys' Jacquard Kurta Pajama with Nehru Jacket
   - Kids' Traditional South Indian Pattu Veshti (Dhoti)
   - Kids' Royal Wedding Sherwani Suit
4. **Festival & Cultural Costumes (5 Products)**:
   - Navratri Mirror-Work Chaniya Choli Set
   - Kerala Traditional Onam Kasavu Saree (Set Mundu)
   - Classical Bharatanatyam Dance Silk Costume
   - Diwali & Pongal Festive Silk Kurta Pajama with Stole
   - Kathak & Classical Folk Dance Costume

Supported by **4 dormant root categories** (`Cosplay & Theatrical`, `Fancy Dress & Party`, `Accessories & Props`, `Special Occasion Costumes`) and **24 child subcategories** across a 32-category database taxonomy.

> **Important Scope Boundary**: The application is strictly a **retail sales** system. Equipment or costume rental functionality, security deposits, hire periods, and return-condition tracking are explicitly outside the project scope.

### 1.3 Definitions, Acronyms, and Abbreviations
- **COD**: Cash on Delivery
- **CSRF**: Cross-Site Request Forgery
- **ERD**: Entity-Relationship Diagram
- **MVC**: Model-View-Controller architectural pattern
- **ORM**: Object-Relational Mapping (SQLAlchemy 2.0)
- **RBAC**: Role-Based Access Control
- **SKU**: Stock Keeping Unit
- **SRS**: Software Requirements Specification
- **Werkzeug**: Underlying WSGI utility library used by Flask for cryptographic password hashing (PBKDF2-HMAC-SHA256)

---

## 2. Overall Description

### 2.1 Product Perspective
Costume Store is an independent, self-contained multi-tiered web application. It runs on a local WSGI application server backed by an embedded SQLite database (`instance/costume_store.db`).

```
+-----------------------------------------------------------+
|                   Presentation Layer                     |
|  (HTML5, CSS3, Vanilla JS, Bootstrap 5, Jinja2 Templates) |
+-----------------------------+-----------------------------+
                              | HTTP / HTTPS Requests
                              v
+-----------------------------------------------------------+
|                   Application Layer                       |
|  (Flask 3.x Routes, Blueprints/Handlers, Session Manager) |
|   - Storefront & Catalogue Controller (26 Products)       |
|   - Shopping Cart & Coupon Engine                         |
|   - Cash on Delivery & Order Fulfillment Engine           |
|   - Role-Based Authentication & Admin Controller          |
+-----------------------------+-----------------------------+
                              | SQLAlchemy ORM
                              v
+-----------------------------------------------------------+
|                      Data Layer                           |
|        (SQLite Embedded Database: costume_store.db)       |
|    - 11 Core Relational Tables with Foreign Key Integrity  |
|    - 32 Categories (4 Public, 4 Dormant, 24 Subcategories)|
+-----------------------------------------------------------+
```

### 2.2 User Classes and Roles
1. **Unauthenticated Visitor (Guest Customer)**: Browses active catalogue, searches, filters, views variants, and manages session cart.
2. **Authenticated Customer**: Registers and logs in, completes Cash on Delivery checkout, and tracks order history.
3. **Store Administrator**: Manages products, variants, categories, and fulfills orders via the protected `/admin/dashboard`. Must be provisioned interactively with verified ownership.

---

## 3. Specific Requirements

### 3.1 Functional Requirements

#### 3.1.1 Authentication & Administrator Ownership Module
- **FR-AUTH-01 (Password Hashing)**: Passwords must be hashed using `werkzeug.security.generate_password_hash` (PBKDF2-HMAC-SHA256) with random salt.
- **FR-AUTH-02 (Zero Hardcoded Credentials)**: All hardcoded credentials (`admin123`, `admin@costumestore.com`) and environment passwords are eliminated.
- **FR-AUTH-03 (Admin Ownership Verification)**: In `scripts/create_admin.py`, modifying an existing administrator account strictly requires verifying the current password and interactive confirmation. Merely supplying matching email is rejected.
- **FR-AUTH-04 (No Silent Promotion)**: Existing customer accounts cannot be elevated to administrator without explicit interactive confirmation.
- **FR-AUTH-05 (Ownership Transfer Protection)**: Creating an administrator while another exists never revokes previous administrators unless transfer is explicitly confirmed.
- **FR-AUTH-06 (No Programmatic Bypass)**: Programmatic bypass flags (`confirm_transfer=True`) are completely omitted.

#### 3.1.2 Shopping Cart & Multi-Variant Integrity
- **FR-CART-01 (Strict Multi-Variant Validation)**: Adding items via `/cart/add` enforces:
  - Variant ID exists.
  - Variant belongs to the target product (`variant.product_id == product.id`).
  - Variant is active (`is_active == True`).
  - Product is active (`is_active == True`).
  - Product category is visible on storefront.
  - Sufficient stock exists (`stock_quantity >= quantity`).
  Mismatched product/variant combinations are rejected with HTTP 400.
- **FR-CART-02 (Coupon Validation)**: Enforces code existence, validity dates, minimum order spend, and applies percentage/fixed discounts.
- **FR-CART-03 (Delivery Fee Logic)**: Orders < ₹1,999 incur ₹99 delivery; orders >= ₹1,999 receive free delivery.

#### 3.1.3 Checkout & Payment Processing
- **FR-PAY-01 (Cash on Delivery — Independently Verified)**: Complete, offline-capable checkout requiring zero third-party credentials. Atomically decrements variant stock within a database transaction.
- **FR-PAY-02 (Razorpay Integration — Implemented Architecture)**: Complete software implementation of server-side order generation and HMAC-SHA256 signature verification, awaiting owner-supplied credentials and live verification.

#### 3.1.4 Email Notifications & Courier Tracking Module
- **FR-NOTIF-01 (Configurable SMTP Email Service)**: Standardized SMTP service (`email_service.py`) supporting TLS (port 587) and SSL (port 465) via `.env` parameters (`MAIL_SERVER`, `MAIL_PORT`, `MAIL_USE_TLS`, `MAIL_USE_SSL`, `MAIL_USERNAME`, `MAIL_PASSWORD`, `MAIL_DEFAULT_SENDER`, `MAIL_ENABLED`, `MAIL_ADMIN_NOTIFICATION_EMAIL`). Operates non-blockingly so mail failures never interrupt order or payment transactions.
- **FR-NOTIF-02 (Order Lifecycle Customer Emails)**: Automated dispatch of branded, responsive multi-part MIME emails upon order placement, payment verification, shipment dispatch, and delivery.
- **FR-NOTIF-03 (Admin New Order Alert)**: Dispatches instant alert notifications to store administration on every placed order.
- **FR-NOTIF-04 (Courier Logistics, Status Audit Trail & Resend Retry)**: Admin captures Courier Partner Name, Airway Bill (AWB) number, Direct Tracking URL, and Fulfillment Notes. Records every update, delivery timestamp, and failure diagnostics in `order_status_log`. Renders live tracking links in the customer order interface and provides one-click notification resend retries for administrators.

#### 3.1.5 Customer Account Deletion & Security Workflows
- **FR-SEC-01 (English-Only Name Validation)**: Restricts customer registration full name to English alphabetic characters and approved punctuation (`^[A-Za-z\s\.\'\-]+$`, 2 to 100 characters).
- **FR-SEC-02 (Customer Self-Service Account Deletion via HMAC-SHA256 Email OTP)**: Enforces 6-digit email OTP verification before customer account deletion. OTP is stored as a cryptographic HMAC-SHA256 verifier with per-challenge salt and message binding using `OTP_SECRET_KEY`, expires in 5 minutes, permits at most 3 attempts, and enforces a 60-second rate-limiting cooldown. If email dispatch fails, the unrevealed challenge is immediately deleted to ensure no active undisclosed token exists.
- **FR-SEC-03 (Statutory Accounting Preservation & Anonymization)**: On customer account deletion, personal records (addresses, wishlists, reviews, tokens) are deleted; orders and payment transactions have their `customer_id` updated to `NULL` to maintain statutory financial logs without orphaned records.
- **FR-SEC-04 (Administrator Account Deletion Immunity)**: Administrator accounts are strictly blocked from using customer deletion workflows.
- **FR-SEC-05 (Token-Based Password Reset)**: Provides secure 256-bit URL token reset with 15-minute expiration and anti-enumeration neutral messaging.

---

## 4. Verification Criteria
The software is verified and accepted when:
1. All 125 automated tests pass with 0 failures (`python -m unittest discover tests -v`).
2. The 26 approved traditional Indian products across the 4 public categories are browsable and accurately presented.
3. The shopping cart enforces strict variant validation.
4. Cash on Delivery orders complete atomically with inventory reduction.
5. The administrator provisioning workflow enforces masked interactive entry and explicit ownership verification.
6. SMTP transactional emails, courier tracking, and account deletion via email OTP function with complete security and reliability.
