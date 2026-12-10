# COSTUME STORE — Traditional Indian Ethnic Wear E-Commerce Platform

A production-grade, local-first Python Flask e-commerce platform engineered specifically for authentic Indian traditional ethnic wear and costumes. Built using Flask 3.x, SQLAlchemy 2.0, SQLite, HTML5, CSS3, JavaScript, and Bootstrap 5.

---

## 1. Quick Start Guide (Windows Local Development)

The application is configured to run entirely on a local Windows workstation with zero cloud or external database dependencies.

### Step 1: Install Dependencies
```powershell
pip install -r requirements.txt
```

### Step 2: Configure Environment
Copy `.env.example` to `.env`:
```powershell
Copy-Item .env.example .env
```
*(The defaults in `.env.example` are pre-configured for instant local development with embedded SQLite and Cash on Delivery).*

### Step 3: Configure Administrator Credentials
Set your administrator account details in `.env`:
```env
ADMIN_EMAIL=admin@localhost
ADMIN_NAME=Admin1
ADMIN_PASSWORD=Admin@123
```
*(The primary administrator account is automatically provisioned and synchronized on application startup from `.env`. The local development environment permits `admin@localhost`, while production strictly enforces fully qualified domain emails. Passwords require 5-criteria complexity and are encrypted with Werkzeug hashes. To update credentials, change `.env` values and restart).*

### Step 4: Run the Application
```powershell
python run.py
```
Open your web browser:
- **Storefront**: [http://127.0.0.1:5000/](http://127.0.0.1:5000/)
- **Product Catalogue**: [http://127.0.0.1:5000/shop](http://127.0.0.1:5000/shop)
- **Admin Portal**: [http://127.0.0.1:5000/admin/dashboard](http://127.0.0.1:5000/admin/dashboard) (Login at `/login` redirects directly to `/admin/dashboard`)

---

## 2. Running Automated Tests

The application includes a comprehensive automated test suite with **193 tests** across 13 test modules covering security hardening, authentication, variant validation, customer registration hardening (layered name heuristics & strict email syntax), complete Indian postal PIN code dataset & cascading selectors, checkout workflows, admin operations, SMTP email integration, order status audit trails with resend retries, HMAC-SHA256 OTP verification, strict OTP secret isolation, Indian location & PIN code validation, live password complexity metering, review moderation, contact messages, inventory restock logs, automated test database isolation, interactive Sales Dashboard analytics, dedicated Sales Reports, product-level refund attribution, controlled user account resets, and multi-format exports (PDF, Excel `.xlsx`, and CSV).

Run the test suite:
```powershell
python -m unittest discover tests -v
```
All **193 tests** execute and pass with zero failures, zero errors, and zero discrepancies.

### Strict Test Database Isolation
Automated tests are isolated from the active production database (`instance/costume_store.db`). Each test suite leverages `tests/test_isolation_helper.py` to spin up an ephemeral test database copy, execute isolated assertions, and dispose of the temporary environment. The built-in safety assertion `assert_not_production_db()` strictly aborts any test that attempts to execute against the production database file.

---

## 3. Project Architecture & Approved Catalogue

### Key Highlights:
- **Retail Sales Exclusively**: Dedicated entirely to sales of authentic Indian garments. No rental models, security deposits, or return inspections.
- **Approved 26-Product Catalogue**: Curated traditional Indian clothing across 4 storefront categories:
  1. **Women's Ethnic Wear** (8 products: Kanchipuram Silk Sarees, Banarasi Silk Sarees, Bridal Lehengas, Anarkalis)
  2. **Men's Traditional Attire** (7 products: Royal Sherwanis, Kurta Pajama Sets, Jodhpuri Bandhgala, Silk Dhotis)
  3. **Kids' Ethnic Costumes** (6 products: Kurta Pajama, Lehenga Choli, Pattu Pavadai, Dhoti Sets)
  4. **Festival & Cultural Costumes** (5 products: Navratri Chaniya Choli, Kathakali Costumes, Diwali Festive Wear)
- **Multi-Variant Inventory**: 97 distinct size and colour inventory units with real-time stock bounds.
- **Strict Variant Validation**: Cart addition enforces that variants belong specifically to the requested active product in an active category. Cross-product variant injection is rejected with HTTP 400.
- **Cash on Delivery & Razorpay**: Dual payment support. Cash on Delivery requires no external API keys; Razorpay supports HMAC-SHA256 signature verification in test/live mode.
- **Hardened Security**: PBKDF2-HMAC-SHA256 password hashing, CSRF session tokens, SQL injection prevention via SQLAlchemy ORM, automatic administrator synchronization via environment variables with zero fallback default passwords, customer promotion conflict protection, and mandatory OTP secret isolation.
- **Advanced Admin Sales Dashboard**: Real-time sales statistics, KPI cards with 30-day comparative growth, interactive Chart.js multi-period sales trends (Daily, Weekly, Monthly, Yearly), inventory health categorization (In-Stock, Low-Stock $\le 5$, Out-of-Stock $= 0$), ranked top-selling products, and order status distribution.
- **Dedicated Sales Reports & Multi-Format Exports**: `/admin/sales-reports` with date range filtering (Today, Yesterday, This Week, This Month, This Year, Custom date range with inversion swap protection), strict accounting metrics (Gross Sales, Discounts, Delivery Fees, Refunds, Net Revenue, AOV), product-wise breakdowns, payment method distribution, and three independent exports: PDF (`reportlab`), Excel `.xlsx` (`openpyxl`), and clean UTF-8 CSV.

---

## 4. Directory Structure

```
Costume-sales/
├── app.py                         # Core Flask application, routes, and business logic
├── config.py                      # Configuration classes (Development, Production, Testing)
├── email_service.py               # Reusable SMTP email and notification service
├── sales_service.py               # Comprehensive sales analytics and multi-format report generator
├── models.py                      # SQLAlchemy ORM models (13 relational tables)
├── run.py                         # Application entrypoint
├── requirements.txt               # Pinned Python package dependencies (including openpyxl, reportlab)
├── .env.example                   # Clean environment template (zero passwords)
├── README.md                      # Project documentation and quickstart
│
├── instance/                      # Local database directory
│   └── costume_store.db           # Active baseline SQLite database
│
├── static/                        # Static assets
│   ├── css/                       # Stylesheets (style.css, admin.css)
│   ├── js/                        # Frontend scripts (main.js, cart.js, india_locations.json)
│   └── images/                    # Approved media
│       ├── categories/            # 4 category header banners
│       ├── products/              # 26 approved product images across categories
│       └── placeholder-costume.*  # Graceful fallback vector assets
│
├── templates/                     # Jinja2 HTML templates
│   ├── base.html                  # Master storefront layout
│   ├── index.html                 # Homepage with hero and featured carousel
│   ├── shop.html                  # Catalogue browsing with search and filters
│   ├── product_details.html       # Multi-variant selector and garment details
│   ├── cart.html                  # Cart review and coupon engine
│   ├── checkout.html              # Shipping form and payment selection
│   ├── order_confirmation.html    # Itemized order confirmation receipt
│   └── admin/                     # Administrative portal templates
│       ├── base.html              # Admin master layout with sidebar navigation
│       ├── dashboard.html         # Advanced sales statistics, KPI cards, Chart.js trends, inventory health
│       └── sales_reports.html     # Dedicated sales reports, date filtering, and multi-format exports
│
├── scripts/                       # Maintenance and automation scripts
│   ├── run_all_tests.py           # Automated test suite executor across all 193 tests
│   ├── audit_image_assets.py      # Image asset verification and integrity script
│   ├── capture_screenshots.py     # Genuine headless Chrome UI screenshot capture
│   ├── generate_contact_sheet.py  # Visual contact sheet documentation generator
│   ├── init_db.py                 # Idempotent database schema initializer
│   ├── seed_database.py           # Approved 26-product Indian ethnic wear catalogue definition
│   └── build_final_submission_zip.py # Clean final release packager
│
├── tests/                         # Automated test suite (193 passing tests)
│   ├── test_isolation_helper.py       # Ephemeral test DB provisioning & production DB safety assertions
│   ├── test_admin_env_sync.py         # Admin credential synchronization & conflict protection (10 tests)
│   ├── test_auth_validation.py        # Authentication & address validation (35 tests)
│   ├── test_controlled_user_reset_and_admin_env.py # Controlled account reset & admin env sync (7 tests)
│   ├── test_costume_store.py          # Core routing & workflows (9 tests)
│   ├── test_local_reset.py            # Local reset & baseline verification (8 tests)
│   ├── test_master_implementation_verification.py # Master verification (7 tests)
│   ├── test_master_security_and_payments.py       # Master security & payments (24 tests)
│   ├── test_post_reorg_security.py    # Post-reorganization hardening (10 tests)
│   ├── test_production_qa.py          # Production boundaries & edge cases (6 tests)
│   ├── test_registration_and_pincode_validation.py # Registration hardening & PIN dataset (26 tests)
│   ├── test_sales_dashboard_and_reports.py        # Sales dashboard, reports & exports (11 tests)
│   ├── test_smtp_and_account_deletion.py          # SMTP & account deletion OTP (24 tests)
│   └── test_storefront_reset_and_admin.py         # Storefront & catalog management (16 tests)
│
└── docs/                          # Comprehensive documentation
    └── submission/                # College submission deliverables
        ├── COSTUME_STORE_PROJECT_REPORT.md  # Formal project report
        ├── SRS.md                           # IEEE 830 software requirements
        ├── DATABASE_DOCUMENTATION.md        # ERD, schemas, data dictionary
        ├── INSTALLATION_GUIDE.md            # Windows setup guide
        ├── USER_MANUAL.md                   # Customer walkthrough guide
        ├── ADMIN_MANUAL.md                  # Store administrator guide
        ├── TESTING_REPORT.md                # 157 test cases & QA report
        ├── SECURITY_REPORT.md               # OWASP review & security audit
        ├── SUBMISSION_CHECKLIST.md          # Viva presentation checklist
        └── screenshots/                     # 15 genuine high-res UI captures
```

---

## 5. College Submission Deliverables

All required academic documents, IEEE 830 specifications, database schemas, manuals, test reports, and genuine application screenshots are organized under:
`docs/submission/`

---

## 6. Deployment — GitHub Pages (static preview) + Flask (full store)

> **GitHub Pages cannot run Python/Flask.** It only hosts static HTML/CSS/JS/images.
> This repo therefore has two deployments — see **[DEPLOYMENT.md](DEPLOYMENT.md)** for the full guide.

| Deployment | Workflow | Live URL |
|---|---|---|
| **Static storefront preview** — GitHub Pages + Vercel (`pages/index.html` + `static/`); no environment variables | [`.github/workflows/pages.yml`](.github/workflows/pages.yml) / [`vercel.json`](vercel.json) | `https://rukshathbegum262003-ops.github.io/COSTUME_STORE/` · `https://costume-store-two.vercel.app/` |
| **CI checks** — install deps, compile, import Flask app, run tests | [`.github/workflows/ci.yml`](.github/workflows/ci.yml) | — (Actions tab) |
| **Full Flask store** — cart, checkout, login, admin, Razorpay | Run locally (`python run.py`) or deploy to Render / Railway / Fly.io / VPS | Your Python host URL |

**To publish the Pages preview:** merge to `master`, set **Settings → Pages → Source: GitHub Actions**, then run **Actions → Deploy to GitHub Pages**. Every push to `master` re-deploys automatically.
