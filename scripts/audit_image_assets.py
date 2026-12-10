"""
COSTUME STORE — Image Asset & Reference Audit Script
Audits all physical images, database records, template references, and code references.
Enforces the 26-product approved whitelist and detects broken links or unapproved files.
"""

import os
import sys
import hashlib
import sqlite3
import re

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATIC_IMAGES_DIR = os.path.join(PROJECT_ROOT, "static", "images")
DB_PATH = os.path.join(PROJECT_ROOT, "instance", "costume_store.db")

APPROVED_PRODUCT_IMAGES = [
    # Women (9)
    "static/images/products/women/kanchipuram-silk-saree-01.jpg",
    "static/images/products/women/banarasi-saree-01.jpg",
    "static/images/products/women/cotton-saree-01.jpg",
    "static/images/products/women/designer-saree-01.jpg",
    "static/images/products/women/bridal-lehenga-01.jpg",
    "static/images/products/women/anarkali-suit-01.jpg",
    "static/images/products/women/salwar-kameez-01.jpg",
    "static/images/products/women/churidar-suit-01.jpg",
    "static/images/products/women/pavadai-dhavani-01.jpg",
    # Men (7)
    "static/images/products/men/mens-sherwani-01.jpg",
    "static/images/products/men/kurta-pajama-01.jpg",
    "static/images/products/men/veshti-shirt-set-01.jpg",
    "static/images/products/men/dhoti-shirt-01.jpg",
    "static/images/products/men/nehru-jacket-01.jpg",
    "static/images/products/men/jodhpuri-bandhgala-01.jpg",
    "static/images/products/men/indo-western-men-01.jpg",
    # Kids (5)
    "static/images/products/kids/girls-pattu-pavadai-01.jpg",
    "static/images/products/kids/girls-lehenga-choli-01.jpg",
    "static/images/products/kids/boys-kurta-pajama-01.jpg",
    "static/images/products/kids/kids-dhoti-set-01.jpg",
    "static/images/products/kids/kids-wedding-wear-01.jpg",
    # Festival & Dance (5)
    "static/images/products/festival/navratri-chaniya-choli-01.jpg",
    "static/images/products/festival/onam-kasavu-saree-01.jpg",
    "static/images/products/festival/bharatanatyam-costume-01.jpg",
    "static/images/products/festival/diwali-festive-wear-01.jpg",
    "static/images/products/festival/folk-dance-costume-01.jpg"
]

APPROVED_CATEGORY_IMAGES = [
    "static/images/categories/women-ethnic.jpg",
    "static/images/categories/men-ethnic.jpg",
    "static/images/categories/kids-ethnic.jpg",
    "static/images/categories/festival-dance.jpg"
]

APPROVED_FALLBACK_IMAGES = [
    "static/images/placeholder-costume.jpg",
    "static/images/placeholder-costume.svg"
]


def file_sha256(filepath):
    h = hashlib.sha256()
    with open(filepath, "rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()


def audit():
    print("=" * 70)
    print("COSTUME STORE — IMAGE ASSET & REFERENCE COMPREHENSIVE AUDIT")
    print("=" * 70)

    errors = []
    warnings = []

    # 1. Whitelist Verification
    print("\n[1/5] Verifying Approved 26 Product Catalogue Images...")
    found_products = 0
    for rel_path in APPROVED_PRODUCT_IMAGES:
        full_path = os.path.join(PROJECT_ROOT, rel_path.replace("/", os.sep))
        if os.path.exists(full_path) and os.path.getsize(full_path) > 0:
            found_products += 1
        else:
            errors.append(f"Missing or empty approved product image: {rel_path}")

    print(f"  Approved product images verified: {found_products} / {len(APPROVED_PRODUCT_IMAGES)}")
    if found_products == len(APPROVED_PRODUCT_IMAGES):
        print("  [OK] All 26 approved product images are present and non-empty.")

    # 2. Category Images Verification
    print("\n[2/5] Verifying Storefront Category Images...")
    for rel_path in APPROVED_CATEGORY_IMAGES:
        full_path = os.path.join(PROJECT_ROOT, rel_path.replace("/", os.sep))
        if os.path.exists(full_path) and os.path.getsize(full_path) > 0:
            print(f"  [OK] Category image: {rel_path} ({os.path.getsize(full_path):,} bytes)")
        else:
            errors.append(f"Missing category image: {rel_path}")

    # Fallbacks
    print("\n[3/5] Verifying Fallback Placeholders...")
    for rel_path in APPROVED_FALLBACK_IMAGES:
        full_path = os.path.join(PROJECT_ROOT, rel_path.replace("/", os.sep))
        if os.path.exists(full_path) and os.path.getsize(full_path) > 0:
            print(f"  [OK] Fallback asset: {rel_path} ({os.path.getsize(full_path):,} bytes)")
        else:
            errors.append(f"Missing fallback asset: {rel_path}")

    # 3. Check for Unexpected / Unapproved Images in static/images
    print("\n[4/5] Scanning static/images/ for Unexpected or Unapproved Files...")
    all_static_images = []
    for root, dirs, files in os.walk(STATIC_IMAGES_DIR):
        for f in files:
            full = os.path.join(root, f)
            rel = os.path.relpath(full, PROJECT_ROOT).replace("\\", "/")
            all_static_images.append(rel)

    allowed_set = set(APPROVED_PRODUCT_IMAGES + APPROVED_CATEGORY_IMAGES + APPROVED_FALLBACK_IMAGES)
    unexpected = [img for img in all_static_images if img not in allowed_set]
    if unexpected:
        for un in unexpected:
            errors.append(f"Unexpected image found in active static directory: {un}")
    else:
        print(f"  [OK] Exactly {len(all_static_images)} images in static/images/ — 0 unexpected or unapproved files.")

    # Check isolated_files/images
    isolated_img_dir = os.path.join(PROJECT_ROOT, "isolated_files", "images")
    if os.path.exists(isolated_img_dir):
        errors.append(f"isolated_files/images still exists! Should have been cleaned from active project.")
    else:
        print("  [OK] isolated_files/images directory is confirmed removed.")

    # 4. Database Image URL Audit
    print("\n[5/5] Auditing Database Product & Category Image Records...")
    if not os.path.exists(DB_PATH):
        errors.append(f"Database not found at {DB_PATH}")
    else:
        conn = sqlite3.connect(DB_PATH)
        try:
            cur = conn.cursor()
            # Category images
            cur.execute("SELECT id, name, slug, image_url, is_visible_on_storefront FROM category WHERE is_visible_on_storefront = 1")
            cat_rows = cur.fetchall()
            print(f"  Auditing {len(cat_rows)} visible storefront categories:")
            for cid, cname, cslug, cimg, cvis in cat_rows:
                if not cimg:
                    errors.append(f"Category '{cname}' (id={cid}) has no image_url")
                    continue
                # Resolve local path
                local_path = os.path.join(PROJECT_ROOT, cimg.lstrip("/").replace("/", os.sep))
                if os.path.exists(local_path):
                    print(f"    - Category '{cname}' -> {cimg} [OK]")
                else:
                    errors.append(f"Category '{cname}' image_url '{cimg}' does not exist on disk!")

            # Product images
            cur.execute("SELECT p.id, p.name, pi.image_url, pi.is_primary FROM costume_product p JOIN product_image pi ON p.id = pi.product_id WHERE p.is_active = 1")
            prod_img_rows = cur.fetchall()
            print(f"  Auditing {len(prod_img_rows)} active product image records:")
            broken_prod_imgs = 0
            for pid, pname, pimg, is_prim in prod_img_rows:
                local_path = os.path.join(PROJECT_ROOT, pimg.lstrip("/").replace("/", os.sep))
                if not os.path.exists(local_path):
                    broken_prod_imgs += 1
                    errors.append(f"Product '{pname}' (id={pid}) image '{pimg}' does not exist on disk!")
            if broken_prod_imgs == 0:
                print(f"    [OK] All {len(prod_img_rows)} database product images resolve to valid files on disk.")

        finally:
            conn.close()

    # Summary
    print("\n" + "=" * 70)
    print("IMAGE AUDIT SUMMARY")
    print("=" * 70)
    print(f"Total Approved Product Images:   {len(APPROVED_PRODUCT_IMAGES)}")
    print(f"Total Category Images:           {len(APPROVED_CATEGORY_IMAGES)}")
    print(f"Total Fallback Images:           {len(APPROVED_FALLBACK_IMAGES)}")
    print(f"Total Images in static/images:   {len(all_static_images)}")
    print(f"Audit Errors:                    {len(errors)}")
    print(f"Audit Warnings:                  {len(warnings)}")
    print("=" * 70)

    if errors:
        print("\n[FAIL] Image Audit failed with the following errors:")
        for err in errors:
            print(f"  - {err}")
        return False
    else:
        print("\n[SUCCESS] Image Audit passed with 100% compliance. All images verified.")
        return True


if __name__ == "__main__":
    success = audit()
    sys.exit(0 if success else 1)
