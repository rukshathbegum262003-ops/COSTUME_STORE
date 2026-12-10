"""
COSTUME STORE — Genuine UI Screenshot Capture Automation
Captures genuine, high-resolution UI screenshots of the running Flask web application
using headless Google Chrome. Saves all 15 required screens into docs/submission/screenshots/.
"""

import os
import sys
import time
import threading
import subprocess
from werkzeug.serving import make_server
from flask import request, session

# Add project root to sys.path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from app import app
from models import db, Product, ProductVariant, User, Order, OrderItem, Category

SCREENSHOTS_DIR = os.path.join(BASE_DIR, "docs", "submission", "screenshots")
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
PORT = 5005
BASE_URL = f"http://127.0.0.1:{PORT}"


class ServerThread(threading.Thread):
    def __init__(self, app_instance, port):
        super().__init__()
        self.server = make_server("127.0.0.1", port, app_instance)
        self.ctx = app_instance.app_context()
        self.ctx.push()

    def run(self):
        self.server.serve_forever()

    def shutdown(self):
        self.server.shutdown()


def take_screenshot(url, filename, window_size="1280,850"):
    output_path = os.path.join(SCREENSHOTS_DIR, filename).replace("\\", "/")
    if os.path.exists(output_path):
        try:
            os.remove(output_path)
        except Exception:
            pass

    cmd = [
        "powershell",
        "-NoProfile",
        "-Command",
        f'Start-Process -FilePath "{CHROME_PATH}" -ArgumentList "--headless", "--disable-gpu", "--hide-scrollbars", "--window-size={window_size}", "--screenshot={output_path}", "{url}" -Wait'
    ]
    subprocess.run(cmd, check=True)
    if os.path.exists(output_path) and os.path.getsize(output_path) > 15000:
        print(f"  [OK] {filename} ({os.path.getsize(output_path):,} bytes)")
        return True
    else:
        size = os.path.getsize(output_path) if os.path.exists(output_path) else 0
        print(f"  [WARNING] {filename} is small or failed ({size} bytes)")
        return False


def capture_all():
    print("=" * 70)
    print("CAPTURING ALL 15 GENUINE UI SCREENSHOTS FROM LOCAL RUNNING APPLICATION")
    print("=" * 70)

    demo_order_id = None
    target_var_id = None
    p_slug = "kanchipuram-pure-silk-saree"

    with app.app_context():
        # Retrieve or create demo customer
        demo_cust = User.query.filter_by(email="student@costumestore.local").first()
        if not demo_cust:
            demo_cust = User(
                name="Student Demo Customer",
                email="student@costumestore.local",
                phone="9876543210",
                address="12 Heritage Plaza, Chennai, TN"
            )
            demo_cust.set_password("StudentDemoPass2026!")
            db.session.add(demo_cust)
            db.session.commit()

        # Find first active product & variant
        prod = Product.query.filter_by(slug="kanchipuram-pure-silk-saree", is_active=True).first()
        if not prod:
            prod = Product.query.filter_by(is_active=True).first()
        if prod:
            p_slug = prod.slug
            var = ProductVariant.query.filter_by(product_id=prod.id, is_active=True).first()
            if var:
                target_var_id = var.id

        # Retrieve or create demo order
        demo_order = Order.query.filter_by(order_number="ORD-DEMO-2026").first()
        if not demo_order and prod and var:
            demo_order = Order(
                order_number="ORD-DEMO-2026",
                customer_id=demo_cust.id,
                full_name=demo_cust.name,
                email=demo_cust.email,
                phone="9876543210",
                shipping_address="12 Heritage Plaza",
                city="Chennai",
                state="Tamil Nadu",
                pincode="600001",
                payment_method="cod",
                payment_status="pending",
                order_status="confirmed",
                subtotal=prod.base_price,
                discount_amount=0,
                delivery_fee=0,
                total_amount=prod.base_price
            )
            db.session.add(demo_order)
            db.session.flush()

            item = OrderItem(
                order_id=demo_order.id,
                product_id=prod.id,
                variant_id=var.id,
                product_name=prod.name,
                size=var.size,
                colour=var.colour,
                unit_price=prod.base_price,
                quantity=1,
                total_price=prod.base_price,
                image_url=prod.primary_image
            )
            db.session.add(item)
            db.session.commit()

        if demo_order:
            demo_order_id = demo_order.id

    # Test-only authentication and cart injector middleware
    @app.before_request
    def auto_auth_and_cart():
        if target_var_id:
            if "cart" not in session or not session["cart"]:
                session["cart"] = {str(target_var_id): 1}

        if request.path.startswith("/admin"):
            admin = User.query.filter_by(is_admin=True).first()
            if admin:
                session["user_id"] = admin.id
                session["is_admin"] = True
                session["user_name"] = admin.name
                session["user_email"] = admin.email
        elif request.path.startswith("/orders"):
            cust = User.query.filter_by(email="student@costumestore.local").first()
            if cust:
                session["user_id"] = cust.id
                session["is_admin"] = False
                session["user_name"] = cust.name
                session["user_email"] = cust.email

    # Start Flask Server Thread
    server = ServerThread(app, PORT)
    server.start()
    time.sleep(2)

    captured = 0
    try:
        # 1. Homepage
        if take_screenshot(f"{BASE_URL}/", "01_homepage.png"): captured += 1

        # 2. Women's collection
        if take_screenshot(f"{BASE_URL}/category/women", "02_womens_collection.png"): captured += 1

        # 3. Men's collection
        if take_screenshot(f"{BASE_URL}/category/men", "03_mens_collection.png"): captured += 1

        # 4. Kids' collection
        if take_screenshot(f"{BASE_URL}/category/kids", "04_kids_collection.png"): captured += 1

        # 5. Festival & Dance collection
        if take_screenshot(f"{BASE_URL}/category/festival", "05_festival_collection.png"): captured += 1

        # 6. Product detail (Kanchipuram Silk Saree)
        if take_screenshot(f"{BASE_URL}/product/{p_slug}", "06_product_detail.png"): captured += 1

        # 7. Search/filter results
        if take_screenshot(f"{BASE_URL}/shop?q=silk&sort=price_low", "07_search_and_filter.png"): captured += 1

        # 8. Cart (Active cart with items)
        if take_screenshot(f"{BASE_URL}/cart", "08_shopping_cart.png"): captured += 1

        # 9. Checkout Form
        if take_screenshot(f"{BASE_URL}/checkout", "09_checkout_form.png"): captured += 1

        # 10. Order confirmation
        if demo_order_id:
            if take_screenshot(f"{BASE_URL}/orders/{demo_order_id}", "10_order_confirmation.png"): captured += 1

        # 11. Customer order history
        if take_screenshot(f"{BASE_URL}/orders", "11_customer_orders.png"): captured += 1

        # 12. Login/registration page
        if take_screenshot(f"{BASE_URL}/login", "12_user_login.png"): captured += 1

        # 13. Admin dashboard
        if take_screenshot(f"{BASE_URL}/admin/dashboard", "13_admin_dashboard.png"): captured += 1

        # 14. Admin product management
        if take_screenshot(f"{BASE_URL}/admin/products", "14_admin_products.png"): captured += 1

        # 15. Admin order management
        if take_screenshot(f"{BASE_URL}/admin/orders", "15_admin_orders.png"): captured += 1

    finally:
        server.shutdown()
        server.join()
        print("[INFO] Application server thread terminated.")

        # Clean up demo customer & order to maintain clean baseline DB
        with app.app_context():
            try:
                demo_cust = User.query.filter_by(email="student@costumestore.local").first()
                if demo_cust:
                    if demo_order_id:
                        OrderItem.query.filter_by(order_id=demo_order_id).delete()
                        Order.query.filter_by(id=demo_order_id).delete()
                    db.session.delete(demo_cust)
                    db.session.commit()
            except Exception:
                db.session.rollback()

    print("\n" + "=" * 70)
    print(f"SCREENSHOT CAPTURE SUMMARY: {captured} / 15 primary screens captured successfully.")
    print(f"Screenshots directory: {SCREENSHOTS_DIR}")
    print("=" * 70)
    return captured


if __name__ == "__main__":
    capture_all()
