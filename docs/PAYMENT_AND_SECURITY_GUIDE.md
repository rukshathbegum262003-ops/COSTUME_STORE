# COSTUME STORE — Payment, Security & Configuration Guide

**Platform:** Python Flask / SQLAlchemy / SQLite  
**Scope:** Security Hardening, Razorpay Integration, Cash on Delivery, Webhooks, and Email Configuration.

---

## 1. Security & Credential Ownership

### 1.1 Environment File Setup (.env)
The application reads environment configuration from `.env`. A template is provided in `.env.example`.
All credentials, API keys, passwords, and secrets must belong to you.

To generate a new cryptographically secure `FLASK_SECRET_KEY`:
```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```
Paste the output into your `.env` file as `FLASK_SECRET_KEY=<your_generated_token>`.

> [!IMPORTANT]
> The application will fail to start if `FLASK_SECRET_KEY` is missing or set to a predictable development default. Never commit `.env` to Git or share it.

### 1.2 Administrator Account Provisioning
Administrator accounts are stored strictly in the database with high-entropy cryptographic password hashing (`werkzeug.security.generate_password_hash`).

To create or reset your administrator account:
```powershell
python scripts/create_admin.py
```
You will be prompted interactively to enter your administrator email and a secure password (password entry is masked for security). Passwords must be at least 8 characters long.

You can also pass arguments directly in PowerShell:
```powershell
python scripts/create_admin.py --email admin@costumestore.local --password "YourStrongPassword123!" --name "Store Administrator"
```

### 1.3 Database Reset Safeguards
The script `scripts/init_db.py` contains protections against accidental data loss:
- Standard execution (`python run.py` or `python scripts/init_db.py`) **never drops tables**.
- The `--reset` flag is destructive and requires explicit typing of `CONFIRM`.
- The database path is verified using `os.path.commonpath()` to ensure it resides strictly inside the project directory. Remote database URLs and outside directories are refused.

---

## 2. Payment Integration: Razorpay Test & Live Mode

### 2.1 Razorpay Account Setup & Test Credentials
1. Sign up or log in at [Razorpay Dashboard](https://dashboard.razorpay.com/).
2. Switch to **Test Mode** using the top-right toggle.
3. Navigate to **Account & Settings** > **API Keys**.
4. Generate a new **Key ID** and **Key Secret**.
5. Copy these values to your local `.env`:
   ```env
   RAZORPAY_MODE=test
   RAZORPAY_KEY_ID=rzp_test_YourKeyIdHere
   RAZORPAY_KEY_SECRET=YourKeySecretHere
   ```

### 2.2 Testing Payments in Test Mode
- Razorpay provides test card details, UPI IDs, and mock net banking:
  - **UPI:** `success@razorpay` (always succeeds), `failure@razorpay` (always fails).
  - **Cards:** Any valid 16-digit test card with future expiry and any 3-digit CVV.
- In test mode, no real money is deducted.

### 2.3 Webhook Support & Signature Verification
The application provides a dedicated webhook endpoint at `/webhook/razorpay`:
- Verifies signatures using HMAC-SHA256 and `RAZORPAY_WEBHOOK_SECRET` on raw request payload bytes.
- Supports events: `payment.captured`, `order.paid`, `payment.failed`.
- Features built-in idempotency: if an order was already confirmed via the checkout modal callback, the webhook safely acknowledges without duplicating orders or deducting inventory twice.
- Confirmed paid orders are never downgraded if a delayed `payment.failed` event arrives.

#### Why Localhost Cannot Directly Receive Webhooks:
Razorpay's servers cannot connect directly to `http://127.0.0.1:5000/`. To test webhooks locally:
1. Use a tunneling tool such as `ngrok`:
   ```powershell
   ngrok http 5000
   ```
2. In Razorpay Dashboard > **Webhooks**, add the public URL:
   `https://<your-ngrok-id>.ngrok-free.app/webhook/razorpay`
3. Set the Secret in Razorpay and in your `.env` as `RAZORPAY_WEBHOOK_SECRET`.
4. Subscribe to `payment.captured` and `payment.failed`.

### 2.4 Live Mode Activation Checklist
When ready to accept real payments in production:
1. Complete Razorpay KYC and activate business account.
2. In Razorpay Dashboard, switch to **Live Mode**.
3. Generate Live API Keys (`rzp_live_...`).
4. Generate a Live Webhook Secret.
5. Update your production environment variables:
   ```env
   RAZORPAY_MODE=live
   RAZORPAY_KEY_ID=rzp_live_YourKeyId
   RAZORPAY_KEY_SECRET=YourLiveKeySecret
   RAZORPAY_WEBHOOK_SECRET=YourLiveWebhookSecret
   ```
6. Verify HTTPS is enabled and enforced.

---

## 3. Cash on Delivery (COD)

### 3.1 Checkout & Eligibility
- Customers can select **Cash on Delivery (COD)** during checkout if enabled in Store Settings.
- Orders placed via COD are assigned:
  - `payment_method = 'cod'`
  - `payment_status = 'pending'`
  - `order_status = 'Confirmed'`
- Variant inventory is deducted atomically upon placement.

### 3.2 Administrative COD Collection
- When the courier delivers the package and collects cash, administrators can record collection:
  - Navigate to **Admin Panel** > **Orders & Delivery** > View Order.
  - Click **Mark COD Payment as Collected**.
  - Order payment status transitions to `collected`.

---

## 4. Email & SMTP Configuration (Gmail)

### 4.1 Gmail SMTP Setup with App Passwords
To send transactional order confirmations via Gmail:
1. Log in to your Google Account.
2. Ensure **2-Step Verification** is enabled under Security.
3. Search for **App Passwords** in your Google Account settings.
4. Create a new App Password named "Costume Store".
5. Google will provide a 16-character password (e.g. `abcd efgh ijkl mnop`).
6. Update your `.env`:
   ```env
   MAIL_USERNAME=your_email@gmail.com
   MAIL_PASSWORD=abcdefghijklmnop
   SMTP_HOST=smtp.gmail.com
   SMTP_PORT=587
   SMTP_FROM=your_email@gmail.com
   SMTP_USE_TLS=true
   ```

### 4.2 Graceful Degradation
If SMTP credentials are not configured:
- The application logs a clean notification (`SMTP mail service is not configured (missing credentials); skipped email`).
- Orders and checkouts succeed normally without interrupting customers.
- SMTP passwords are never printed or exposed in logs.
