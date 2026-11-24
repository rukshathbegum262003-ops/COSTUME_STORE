# Installation and Execution Guide
## COSTUME STORE — Traditional Indian Ethnic Wear E-Commerce Platform

---

### Target Environment
- **Operating System**: Microsoft Windows 10 / Windows 11 (64-bit)
- **Programming Language**: Python 3.10+ (Tested up to Python 3.12)
- **Execution Mode**: Local Workstation Development & Demonstration
- **Application Startup**: `python run.py`
- **Default Local URL**: `http://127.0.0.1:5000`

---

## 1. Prerequisites and System Requirements

Before running the application, ensure the following software is installed on your Windows computer:

1. **Python 3.10 or Higher**:
   - Download the official Windows installer from [python.org](https://www.python.org/downloads/).
   - During installation, check the box: **"Add python.exe to PATH"**.
   - Verify in PowerShell or Command Prompt:
     ```powershell
     python --version
     pip --version
     ```
2. **Git for Windows (Optional)**:
   - For repository cloning and branch management.
3. **Web Browser**:
   - Google Chrome, Microsoft Edge, or Mozilla Firefox.

---

## 2. Step-by-Step Installation

### Step 1: Open the Project Directory
Open PowerShell or Command Prompt in the project folder:
```powershell
cd D:\Projects\Costume-sales
```

### Step 2: Create and Activate a Python Virtual Environment (Recommended)
Isolating dependencies ensures a reproducible environment:
```powershell
# Create a virtual environment named .venv
python -m venv .venv

# Activate the virtual environment
.\.venv\Scripts\Activate.ps1
```
*(If PowerShell displays an Execution Policy restriction, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` first).*

### Step 3: Install Required Dependencies
Install the pinned application packages from `requirements.txt`:
```powershell
pip install -r requirements.txt
```

Verify key packages installed:
```powershell
pip show Flask Flask-SQLAlchemy Werkzeug
```

---

## 3. Environment Configuration (`.env`)

The application loads its operational parameters via python-dotenv from a local `.env` file.

### Step 1: Create `.env` from `.env.example`
Copy the template file to `.env`:
```powershell
Copy-Item .env.example .env
```

### Step 2: Configure Environment Keys
Open `.env` in any text editor (e.g., Notepad, VS Code) and set your local parameters:

```ini
# Flask Secret Key (Required for secure sessions and CSRF tokens)
# Generate a secure key using: python -c "import secrets; print(secrets.token_hex(32))"
FLASK_SECRET_KEY=costume_store_local_dev_secret_key_2026_submission

# OTP HMAC Verification Secret Key (Required for customer account deletion and password recovery)
OTP_SECRET_KEY=costume_store_otp_hmac_secret_key_2026_secure

# Flask Environment Mode
FLASK_ENV=development
DEBUG=True

# Database Configuration (Defaults to embedded SQLite database)
DATABASE_URL=sqlite:///instance/costume_store.db

# Server Bindings
HOST=127.0.0.1
PORT=5000

# Payment Gateway Configuration (Razorpay - Optional)
# Leave blank for Cash on Delivery (COD) only mode
RAZORPAY_KEY_ID=
RAZORPAY_KEY_SECRET=

# Email Configuration (SMTP - Transactional Notifications & OTP)
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USE_SSL=False
MAIL_USERNAME=
MAIL_PASSWORD=
MAIL_DEFAULT_SENDER=
MAIL_ENABLED=False
MAIL_ADMIN_NOTIFICATION_EMAIL=
```

### Step 3: Setting Up Gmail App Password for SMTP Email

To enable automated order receipts, courier tracking alerts, password resets, and customer deletion OTPs via Gmail:
1. Log in to your Google Account at [https://myaccount.google.com/](https://myaccount.google.com/).
2. Navigate to **Security** and ensure **2-Step Verification** is enabled.
3. In the search bar at the top, type `App Passwords` and click on **App Passwords**.
4. Enter an application name (e.g. `Costume Store Development`).
5. Click **Create**; Google will display a 16-character passcode (e.g., `abcd efgh ijkl mnop`).
6. Copy this 16-character code and set it in your `.env`:
   ```ini
   MAIL_SERVER=smtp.gmail.com
   MAIL_PORT=587
   MAIL_USE_TLS=True
   MAIL_USE_SSL=False
   MAIL_USERNAME=your_gmail@gmail.com
   MAIL_PASSWORD=abcdefghijklmnop
   MAIL_DEFAULT_SENDER=orders@costumestore.local
   MAIL_ENABLED=True
   MAIL_ADMIN_NOTIFICATION_EMAIL=admin@costumestore.local
   ```
7. When `MAIL_ENABLED=False` (default), the platform operates in safe disconnected mode where orders, checkouts, and admin updates proceed normally with emails skipped gracefully.

> **Security Note**: Never commit your active `.env` file to version control. The `.gitignore` file is pre-configured to strictly exclude `.env`.

---

## 4. Database Setup & Baseline Verification

The Costume Store project comes with a fully verified, baseline SQLite database at `instance/costume_store.db` containing:
- 26 authentic Indian costumes across 4 visible storefront categories:
  - Women's Collection: 9 products
  - Men's Collection: 7 products
  - Kids' Collection: 5 products
  - Festival & Dance: 5 products
- 97 distinct size and colour inventory variants
- 26 approved product images
- 4 active promotional coupons (`WELCOME10`, `FESTIVE15`, `TRADITIONAL20`, `FREESHIP`)
- 10 store settings

To verify database integrity without altering any data:
```powershell
python -c "from app import app, db; from app.models import Product, Category; print('Products:', Product.query.count()); print('Categories:', Category.query.count())"
```
Expected output:
```
Products: 26
Categories: 32
```

---

## 5. Administrator Provisioning & Ownership Verification

The project uses an interactive, secure provisioning tool that prompts for your administrator password with masked input and enforces strong password security (minimum 8 characters with mixed letters and numbers). It never accepts passwords via CLI arguments or environment variables.

To create or establish ownership of an administrator account:
```powershell
python scripts/create_admin.py --email admin@costumestore.local --name "Store Administrator"
```

### Ownership Verification Protocol:
1. **Existing Administrator with Same Email**: If an administrator account already exists under the target email (such as the baseline `admin@costumestore.local`), the script strictly requires you to authenticate by entering the current administrator password. It then requires an explicit interactive confirmation (`yes`) before modifying credentials. If current password authentication fails, the tool refuses modification with an explanation of manual recovery steps.
2. **Existing Customer Account**: If a standard customer account exists with that email, the script prevents silent elevation and requires explicit interactive confirmation (`yes`) before granting administrator privileges.
3. **Revoking / Transferring from Other Administrators**: When provisioning a new administrator, the script will prompt interactively whether you wish to transfer exclusive ownership and revoke existing administrators.
4. **Password Validation**: Enforces at least 8 characters containing both letters and numeric digits.

---

## 6. Running the Application

Launch the local development server:
```powershell
python run.py
```

Expected terminal output:
```
======================================================================
  COSTUME STORE - Local Development Server
======================================================================
  * Storefront URL : http://127.0.0.1:5000
  * Admin Portal   : http://127.0.0.1:5000/admin/login
  * Active DB      : instance\costume_store.db
  * Environment    : development
======================================================================
Press CTRL+C to quit.
```

### Accessing the Application:
- **Storefront**: Open your web browser and navigate to `http://127.0.0.1:5000`.
- **Customer Shopping**: Browse categories, add garments to the cart, apply coupon `WELCOME10`, and complete a Cash on Delivery order.
- **Admin Panel**: Navigate to `http://127.0.0.1:5000/admin/login` and log in with your provisioned administrator credentials.

---

## 7. Running the Automated Test Suite

The project includes 125 comprehensive unit and regression tests covering security hardening, authentication, variant validation, checkout workflows, atomic admin ownership transfer, private authorization workflows, admin operations, SMTP email notifications, order status audit trails with resend retries, HMAC-SHA256 OTP verification, strict OTP secret isolation, and automated test database isolation.

Run the entire test suite with:
```powershell
python -m unittest discover tests -v
```

Expected output:
```
Ran 125 tests in ~75s
OK
```
All 125 tests execute and pass with zero failures and zero errors.

> **Database Safety Invariant**: Automated tests never modify or contaminate the active production database (`instance/costume_store.db`). Each test suite leverages `tests/test_isolation_helper.py` to provision an ephemeral isolated database copy and asserts `assert_not_production_db()`, guaranteeing the production catalogue remains completely pristine.

---

## 8. Troubleshooting & FAQ

### Issue: Port 5000 is already in use
If another application is using port 5000:
```powershell
python run.py --port 5001
```
Or edit `PORT=5001` in your `.env` file.

### Issue: Database locked error (`sqlite3.OperationalError: database is locked`)
Ensure that only one instance of `python run.py` or interactive python terminal is accessing `instance/costume_store.db` at a time. Close any open SQLite viewer tools.

### Issue: Images not rendering
Ensure that the `static/images/products/` folder contains the 26 approved JPG images. If any image is absent, the application gracefully displays the fallback costume vector asset `static/images/placeholder-costume.svg`.
