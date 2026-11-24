"""
COSTUME STORE — Local Development Server Entrypoint
Usage:
    python run.py

Automatically verifies database existence, seeds initial catalogue if missing,
and starts the local development server on http://127.0.0.1:5000.
"""

import os
import sys
import webbrowser
from threading import Timer

# Ensure local development configuration
os.environ.setdefault('FLASK_ENV', 'development')

from app import app
from models import db, Product
from scripts.init_db import init_db


def ensure_database():
    """Verify database exists and is properly seeded with the 26 approved products."""
    with app.app_context():
        try:
            prod_count = Product.query.filter_by(is_active=True).count()
            if prod_count < 26:
                print(f"[INFO] Initializing and seeding local database (current count: {prod_count})...")
                init_db()
        except Exception:
            print("[INFO] Database uninitialized. Running initial schema setup and catalogue seeding...")
            init_db()


def main():
    ensure_database()

    port = int(os.environ.get("PORT", 5000))
    host = os.environ.get("HOST", "127.0.0.1")

    print("\n" + "=" * 68)
    print("  COSTUME STORE — LOCAL DEVELOPMENT SERVER")
    print("=" * 68)
    print(f"  * Storefront URL:      http://{host}:{port}/")
    print(f"  * Product Catalogue:   http://{host}:{port}/shop")
    print(f"  * Admin Panel Login:   http://{host}:{port}/admin/login")
    print(f"  * Active Catalogue:    26 Indian Traditional Attire Products")
    print(f"  * Database:            instance/costume_store.db")
    print(f"  * Need an Admin?       python scripts/create_admin.py")
    print("=" * 68 + "\n")

    # Define URL before opening browser
    url = f"http://{host}:{port}/"

    # Automatically open browser
    Timer(1.5, lambda: webbrowser.open_new_tab(url)).start()

    app.run(
        host=host,
        port=port,
        debug=True,
        use_reloader=False
    )


if __name__ == '__main__':
    main()