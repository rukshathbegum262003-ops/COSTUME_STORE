"""
COSTUME STORE — Visual Contact Sheet Generator
Generates:
  1. antigravity_files/reports/final_retained_images_contact_sheet.html
  2. antigravity_files/reports/final_retained_images_contact_sheet.jpg
Visualizing all 26 approved product catalogue images, 4 category banners, and fallbacks.
"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORTS_DIR = os.path.join(PROJECT_ROOT, "antigravity_files", "reports")
os.makedirs(REPORTS_DIR, exist_ok=True)

HTML_OUT = os.path.join(REPORTS_DIR, "final_retained_images_contact_sheet.html")
JPG_OUT = os.path.join(REPORTS_DIR, "final_retained_images_contact_sheet.jpg")

CATEGORIES_DATA = [
    {
        "category": "Women's Collection (9 Products)",
        "slug": "women",
        "images": [
            ("Kanchipuram Pure Silk Saree", "static/images/products/women/kanchipuram-silk-saree-01.jpg"),
            ("Banarasi Zari Woven Silk Saree", "static/images/products/women/banarasi-saree-01.jpg"),
            ("Handloom Cotton Ikat Saree", "static/images/products/women/cotton-saree-01.jpg"),
            ("Embroidered Designer Saree", "static/images/products/women/designer-saree-01.jpg"),
            ("Bridal Lehenga Choli Ensemble", "static/images/products/women/bridal-lehenga-01.jpg"),
            ("Floor-Length Anarkali Suit", "static/images/products/women/anarkali-suit-01.jpg"),
            ("Traditional Punjabi Salwar Kameez", "static/images/products/women/salwar-kameez-01.jpg"),
            ("Chanderi Silk Churidar Suit", "static/images/products/women/churidar-suit-01.jpg"),
            ("Traditional Pavadai Dhavani", "static/images/products/women/pavadai-dhavani-01.jpg"),
        ]
    },
    {
        "category": "Men's Collection (7 Products)",
        "slug": "men",
        "images": [
            ("Royal Embroidered Sherwani", "static/images/products/men/mens-sherwani-01.jpg"),
            ("Pure Silk Kurta Pajama", "static/images/products/men/kurta-pajama-01.jpg"),
            ("Pure Silk Veshti & Shirt Set", "static/images/products/men/veshti-shirt-set-01.jpg"),
            ("Traditional Cotton Dhoti Set", "static/images/products/men/dhoti-shirt-01.jpg"),
            ("Silk Brocade Nehru Jacket", "static/images/products/men/nehru-jacket-01.jpg"),
            ("Royal Jodhpuri Bandhgala Suit", "static/images/products/men/jodhpuri-bandhgala-01.jpg"),
            ("Indo-Western Asymmetric Kurta", "static/images/products/men/indo-western-men-01.jpg"),
        ]
    },
    {
        "category": "Kids' Collection (5 Products)",
        "slug": "kids",
        "images": [
            ("Girls' Pure Silk Pattu Pavadai", "static/images/products/kids/girls-pattu-pavadai-01.jpg"),
            ("Girls' Embroidered Lehenga Choli", "static/images/products/kids/girls-lehenga-choli-01.jpg"),
            ("Boys' Jacquard Kurta Pajama", "static/images/products/kids/boys-kurta-pajama-01.jpg"),
            ("Boys' Traditional Dhoti Set", "static/images/products/kids/kids-dhoti-set-01.jpg"),
            ("Kids' Royal Wedding Sherwani", "static/images/products/kids/kids-wedding-wear-01.jpg"),
        ]
    },
    {
        "category": "Festival & Dance (5 Products)",
        "slug": "festival",
        "images": [
            ("Navratri Mirror-Work Chaniya Choli", "static/images/products/festival/navratri-chaniya-choli-01.jpg"),
            ("Onam Traditional Kasavu Saree", "static/images/products/festival/onam-kasavu-saree-01.jpg"),
            ("Bharatanatyam Classical Dance Silk", "static/images/products/festival/bharatanatyam-costume-01.jpg"),
            ("Diwali Festive Silk Kurta Ensemble", "static/images/products/festival/diwali-festive-wear-01.jpg"),
            ("Folk Dance Garba Costume Ensemble", "static/images/products/festival/folk-dance-costume-01.jpg"),
        ]
    },
    {
        "category": "Storefront Categories & Placeholders (6 Assets)",
        "slug": "categories-and-fallbacks",
        "images": [
            ("Women Category Banner", "static/images/categories/women-ethnic.jpg"),
            ("Men Category Banner", "static/images/categories/men-ethnic.jpg"),
            ("Kids Category Banner", "static/images/categories/kids-ethnic.jpg"),
            ("Festival Category Banner", "static/images/categories/festival-dance.jpg"),
            ("Fallback Placeholder (JPG)", "static/images/placeholder-costume.jpg"),
            ("Fallback Placeholder (SVG)", "static/images/placeholder-costume.svg")
        ]
    }
]


def generate_html():
    html_parts = [
        "<!DOCTYPE html>",
        "<html lang='en'>",
        "<head>",
        "  <meta charset='UTF-8'>",
        "  <title>Costume Store — Final Retained Image Assets Contact Sheet</title>",
        "  <style>",
        "    :root { --primary: #5B0E1E; --accent: #D4AF37; --bg: #FAF7F2; --card-bg: #FFFFFF; --text: #2C2C2C; }",
        "    body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background: var(--bg); color: var(--text); margin: 0; padding: 40px 20px; }",
        "    .container { max-width: 1400px; margin: 0 auto; }",
        "    header { text-align: center; margin-bottom: 50px; padding-bottom: 24px; border-bottom: 2px solid var(--accent); }",
        "    h1 { color: var(--primary); font-size: 2.4rem; margin: 0 0 10px 0; }",
        "    .badge { display: inline-block; padding: 6px 14px; background: var(--primary); color: #FFF; border-radius: 20px; font-weight: 600; font-size: 0.9rem; }",
        "    .category-section { margin-bottom: 50px; }",
        "    .category-title { font-size: 1.5rem; color: var(--primary); border-left: 5px solid var(--accent); padding-left: 12px; margin-bottom: 20px; }",
        "    .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 24px; }",
        "    .card { background: var(--card-bg); border-radius: 10px; overflow: hidden; box-shadow: 0 4px 15px rgba(0,0,0,0.06); border: 1px solid #EAE3D6; display: flex; flex-direction: column; }",
        "    .card-img-wrap { width: 100%; height: 320px; background: #F0EAE1; overflow: hidden; display: flex; align-items: center; justify-content: center; }",
        "    .card-img-wrap img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.3s ease; }",
        "    .card-img-wrap:hover img { transform: scale(1.04); }",
        "    .card-info { padding: 16px; flex-grow: 1; display: flex; flex-direction: column; justify-content: space-between; }",
        "    .prod-name { font-weight: 700; font-size: 0.95rem; margin-bottom: 8px; color: #1A1A1A; line-height: 1.3; }",
        "    .prod-path { font-family: monospace; font-size: 0.75rem; color: #666; word-break: break-all; margin-bottom: 8px; background: #F9F6F0; padding: 4px 6px; border-radius: 4px; }",
        "    .prod-meta { display: flex; justify-content: space-between; font-size: 0.8rem; color: #888; font-weight: 500; border-top: 1px solid #EEE; padding-top: 8px; }",
        "  </style>",
        "</head>",
        "<body>",
        "  <div class='container'>",
        "    <header>",
        "      <h1>COSTUME STORE — APPROVED IMAGE ASSET CONTACT SHEET</h1>",
        "      <p><span class='badge'>26 Approved Catalogue Products</span> &nbsp; <span class='badge'>4 Category Banners</span> &nbsp; <span class='badge'>2 Clean Fallbacks</span></p>",
        "      <p style='color: #666;'>100% Genuine Indian Traditional Attire Imagery &bull; Strict Whitelist Enforced &bull; Zero Unapproved Assets</p>",
        "    </header>"
    ]

    for cat in CATEGORIES_DATA:
        html_parts.append(f"    <section class='category-section'>")
        html_parts.append(f"      <h2 class='category-title'>{cat['category']}</h2>")
        html_parts.append(f"      <div class='grid'>")
        for name, rel_path in cat["images"]:
            full_path = os.path.join(PROJECT_ROOT, rel_path.replace("/", os.sep))
            if os.path.exists(full_path):
                size_kb = os.path.getsize(full_path) / 1024
                # Get dimensions
                try:
                    with Image.open(full_path) as im:
                        dim = f"{im.width} &times; {im.height}px"
                except Exception:
                    dim = "Vector SVG"
            else:
                size_kb = 0
                dim = "Missing"

            # Image src path relative to reports dir
            src_rel = os.path.relpath(full_path, REPORTS_DIR).replace("\\", "/")

            html_parts.append(f"""
        <div class='card'>
          <div class='card-img-wrap'>
            <img src='{src_rel}' alt='{name}' loading='lazy'>
          </div>
          <div class='card-info'>
            <div class='prod-name'>{name}</div>
            <div class='prod-path'>{rel_path}</div>
            <div class='prod-meta'>
              <span>{dim}</span>
              <span>{size_kb:.1f} KB</span>
            </div>
          </div>
        </div>""")
        html_parts.append(f"      </div>")
        html_parts.append(f"    </section>")

    html_parts.extend([
        "  </div>",
        "</body>",
        "</html>"
    ])

    with open(HTML_OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(html_parts))
    print(f"[OK] Generated HTML contact sheet: {HTML_OUT}")


def generate_jpg():
    # Grid of all 26 product images + 4 category images + 2 fallbacks = 32 images
    # 6 columns x 6 rows (36 cells, 32 used)
    cols = 6
    thumb_w, thumb_h = 320, 400
    padding = 24
    header_h = 160
    
    # Collect all image tuples (title, rel_path)
    all_items = []
    for cat in CATEGORIES_DATA:
        for title, rel in cat["images"]:
            all_items.append((title, rel))

    num_items = len(all_items)
    rows = (num_items + cols - 1) // cols

    total_w = cols * thumb_w + (cols + 1) * padding
    total_h = header_h + rows * (thumb_h + 60) + (rows + 1) * padding

    sheet = Image.new("RGB", (total_w, total_h), color="#FAF7F2")
    draw = ImageDraw.Draw(sheet)

    # Fonts
    try:
        f_title = ImageFont.truetype("arial.ttf", 42)
        f_sub = ImageFont.truetype("arial.ttf", 22)
        f_label = ImageFont.truetype("arial.ttf", 15)
        f_path = ImageFont.truetype("arial.ttf", 12)
    except Exception:
        f_title = f_sub = f_label = f_path = ImageFont.load_default()

    # Header banner
    draw.rectangle([(0, 0), (total_w, header_h)], fill="#5B0E1E")
    draw.text((total_w // 2, 45), "COSTUME STORE — APPROVED CATALOGUE IMAGE ASSETS", fill="#D4AF37", font=f_title, anchor="mm")
    draw.text((total_w // 2, 105), "26 Approved Products  |  4 Storefront Category Banners  |  2 Neutral Fallback Assets", fill="#FFFFFF", font=f_sub, anchor="mm")

    for idx, (title, rel) in enumerate(all_items):
        r = idx // cols
        c = idx % cols

        x = padding + c * (thumb_w + padding)
        y = header_h + padding + r * (thumb_h + 60 + padding)

        full_path = os.path.join(PROJECT_ROOT, rel.replace("/", os.sep))
        draw.rectangle([(x, y), (x + thumb_w, y + thumb_h + 60)], fill="#FFFFFF", outline="#D4AF37", width=1)

        # Draw image
        if os.path.exists(full_path):
            try:
                with Image.open(full_path) as im:
                    im_copy = im.convert("RGB")
                    im_copy.thumbnail((thumb_w, thumb_h), Image.Resampling.LANCZOS)
                    # paste centered
                    im_w, im_h = im_copy.size
                    paste_x = x + (thumb_w - im_w) // 2
                    paste_y = y + (thumb_h - im_h) // 2
                    sheet.paste(im_copy, (paste_x, paste_y))
            except Exception:
                draw.rectangle([(x + 2, y + 2), (x + thumb_w - 2, y + thumb_h - 2)], fill="#EAE3D6")
                draw.text((x + thumb_w // 2, y + thumb_h // 2), "SVG Asset", fill="#5B0E1E", font=f_label, anchor="mm")
        else:
            draw.rectangle([(x + 2, y + 2), (x + thumb_w - 2, y + thumb_h - 2)], fill="#FFDDDD")
            draw.text((x + thumb_w // 2, y + thumb_h // 2), "Missing", fill="#CC0000", font=f_label, anchor="mm")

        # Label & path
        short_title = title if len(title) <= 32 else title[:29] + "..."
        filename = os.path.basename(rel)
        draw.text((x + thumb_w // 2, y + thumb_h + 18), short_title, fill="#1A1A1A", font=f_label, anchor="mm")
        draw.text((x + thumb_w // 2, y + thumb_h + 40), filename, fill="#777777", font=f_path, anchor="mm")

    sheet.save(JPG_OUT, "JPEG", quality=90)
    print(f"[OK] Generated JPG contact sheet: {JPG_OUT} ({total_w}x{total_h}px)")


if __name__ == "__main__":
    generate_html()
    generate_jpg()
