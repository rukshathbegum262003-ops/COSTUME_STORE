# COSTUME STORE — Local Development Guide

This guide covers setup, database initialization, administrator account provisioning, and running the Costume Store application locally on Windows with Python and SQLite.

---

## 1. Prerequisites

- **Python 3.10+** (tested on Python 3.11)
- **PowerShell** or Command Prompt
- Virtual environment (recommended)

---

## 2. Quick Start

### Step 1: Install Dependencies
```powershell
pip install -r requirements.txt
```

### Step 2: Initialize Database and Seed 26 Products
Run the database initialization script to create tables in `instance/costume_store.db` and seed the 26 authentic Indian traditional products across the 4 active categories:
```powershell
python scripts/init_db.py --reset
```
*Note: This creates a clean database with 0 customers, 0 orders, 0 reviews, and 0 payments.*

### Step 3: Create an Administrator Account
Create a local administrator securely without hardcoded credentials:
```powershell
python scripts/create_admin.py --email admin@costumestore.local --name "Store Administrator"
```
Or simply run:
```powershell
python scripts/create_admin.py
```
and enter your credentials interactively when prompted.

### Step 4: Run the Local Development Server
```powershell
python run.py
```
Open your browser to:
- **Storefront & Featured Products:** [http://127.0.0.1:5000/](http://127.0.0.1:5000/)
- **Product Catalogue (Horizontal Toolbar):** [http://127.0.0.1:5000/shop](http://127.0.0.1:5000/shop)
- **Admin Dashboard Login:** [http://127.0.0.1:5000/admin/login](http://127.0.0.1:5000/admin/login)

---

## 3. Directory Layout

```
Costume-sales/
├── app.py                # Core Flask application and routes
├── config.py             # Configuration (clean, local SQLite fallback)
├── models.py             # SQLAlchemy database models
├── requirements.txt      # Python dependencies
├── run.py                # Single clean entrypoint to run the local app
├── README.md             # Project overview and instructions
├── .env.example          # Template for local environment variables
├── instance/             # Local SQLite database (costume_store.db)
├── static/               # Active assets (images, css, js)
│   └── images/
│       ├── products/     # 26 active product images (women/, men/, kids/, festival/)
│       ├── categories/   # 4 active category banners
│       ├── hero/         # Homepage hero carousel banners
│       └── banners/      # Promotional banners
├── templates/            # Active Jinja2 templates
├── tests/                # Automated test suites
├── scripts/              # Local development scripts
│   ├── init_db.py        # Initializes clean schema & seeds 26 products
│   ├── create_admin.py   # Secure admin account provisioning
│   └── seed_database.py  # Standalone idempotent catalogue seed script
├── docs/                 # Active documentation
│   └── LOCAL_DEVELOPMENT_GUIDE.md
├── isolated_files/       # Archived obsolete files from previous versions
└── antigravity_files/    # AI workspace history (scripts, reports, analysis)
```

---

## 4. Product Catalogue (26 Approved Products)

### Women's Collection (9 products)
1. `kanchipuram-silk-saree-01` — Kanchipuram Pure Silk Saree with Real Zari Border
2. `banarasi-saree-01` — Banarasi Zari Woven Katan Silk Saree
3. `cotton-saree-01` — Pure Handloom Cotton Saree (Sambalpuri Ikat Weave)
4. `designer-saree-01` — Embroidered Designer Georgette Saree
5. `bridal-lehenga-01` — Embroidered Designer Bridal Lehenga Choli Ensemble
6. `anarkali-suit-01` — Floor-Length Embroidered Anarkali Suit
7. `salwar-kameez-01` — Traditional Punjabi Salwar Kameez Suit
8. `churidar-suit-01` — Chanderi Silk Churidar Kurta Set
9. `pavadai-dhavani-01` — Traditional Pavadai Dhavani (Half Saree)

### Men's Collection (7 products)
10. `mens-sherwani-01` — Royal Heritage Hand-Embroidered Raw Silk Sherwani
11. `kurta-pajama-01` — Handloom Dupion Silk Kurta Pajama Set
12. `veshti-shirt-01` — Traditional South Indian Art Silk Veshti & Stitched Shirt Set
13. `dhoti-shirt-01` — Traditional Pure Combed Cotton Dhoti & Angavastram Set
14. `nehru-jacket-01` — Classic Woven Silk Blend Nehru Bundi Jacket
15. `jodhpuri-bandhgala-01` — Royal Jodhpuri Bandhgala Suit Set
16. `indo-western-men-01` — Contemporary Indo-Western Cowl Kurta Jacket Ensemble

### Kids' Collection (5 products)
17. `girls-pattu-pavadai-01` — Girls Pure Silk Traditional Pattu Pavadai Set
18. `girls-lehenga-choli-01` — Girls Floral Embroidered Festive Lehenga Choli
19. `boys-kurta-pajama-01` — Boys Royal Jacquard Silk Kurta Pajama with Nehru Jacket
20. `kids-dhoti-set-01` — Boys Traditional Silk-Cotton Pattu Veshti Dhoti Set
21. `kids-wedding-wear-01` — Boys Royal Brocade Wedding Sherwani Suit

### Festival & Dance (5 products)
22. `navratri-chaniya-choli-01` — Authentic Gujarati Navratri Garba Chaniya Choli Ensemble
23. `onam-kasavu-saree-01` — Authentic Kerala Handloom Kasavu Set Mundu Saree
24. `diwali-festive-wear-01` — Festive Deepavali Embroidered Georgette Kurta Sharara Set
25. `bharatanatyam-costume-01` — Classical Dharmavaram Art Silk Bharatanatyam Dance Costume
26. `folk-dance-costume-01` — Traditional Indian Folk Dance (Kathak / Kalbelia) Costume

---

## 5. Running Automated Tests

Run the full automated test suite using unittest:
```powershell
python -m unittest discover tests -v
```
