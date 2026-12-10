# COSTUME STORE — Deployment Guide

This repo supports a **static storefront preview** and a separate **full Flask app**:

| | Static preview (GitHub Pages / Vercel) | Full Flask app |
|---|---|---|
| What you get | Landing page + catalogue images | Working store: cart, checkout, login, admin, Razorpay, DB |
| Needs environment variables? | ❌ No | ✅ Yes, for a production backend |
| Runs Python / Flask / database? | ❌ No — static hosting only | ✅ Yes |
| Best for | Portfolio / demo link / showcasing the design | Real sales, testing checkout & admin |

---

## 1. Static storefront preview — GitHub Pages and Vercel

**Source:** [`pages/index.html`](pages/index.html) + [`static/`](static/) (real CSS & images)
**GitHub Pages URL:** `https://rukshathbegum262003-ops.github.io/COSTUME_STORE/`
**Vercel URL:** `https://costume-store-two.vercel.app/`

### GitHub Pages setup

1. Merge the workflow to the default branch **`master`**.
2. Go to **GitHub repo → Settings → Pages → Build and deployment → Source: `GitHub Actions`**.
3. Push to `master` or run **Actions → Deploy to GitHub Pages**.

### Vercel setup — no environment variables required

1. Import this GitHub repo into Vercel and leave **Root Directory** at the repository root.
2. Use the **Other** framework preset (no Python function or backend).
3. The committed [`vercel.json`](vercel.json) builds `_site/` from the static preview page and assets, then serves that directory. No secret, database, or environment variable is needed for this static deployment.
4. Redeploy the latest `master` commit and open the Vercel URL above.

Every push to `master` redeploys automatically once the Vercel project is connected to the repo.

### What this static site does not include

- No cart, checkout, login, admin, search backend, Razorpay, or database — those require the full Flask app.
- Flask routes such as `/shop`, `/cart`, and `/admin/login` are not part of the static preview.

### Limitations (important)

- No cart, checkout, login, admin, search backend, Razorpay, or database — those need Python.
- Links like `/shop`, `/cart`, `/admin/login` from the Flask templates **do not exist** on Pages. The preview page (`pages/index.html`) is a standalone static page that explains this and links to the full app.

---

## 2. Full Flask app — run it for real

### Option A — Run locally (fastest)

```bash
pip install -r requirements.txt
cp .env.example .env        # then set FLASK_SECRET_KEY, OTP_SECRET_KEY, ADMIN_*
python run.py               # → http://127.0.0.1:5000/
```

Admin login: `http://127.0.0.1:5000/admin/login` (credentials from `.env` `ADMIN_*`).

### Option B — Deploy to a Python host (Render / Railway / Fly.io / VPS)

GitHub Pages **cannot** host this option — you need a host that runs Python.

**Render (free tier, ~5 min):**

1. Push to GitHub (this repo).
2. [render.com](https://render.com) → New → **Web Service** → connect `rukshathbegum262003-ops/COSTUME_STORE`.
3. Settings:
   - **Runtime:** Python
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app --bind 0.0.0.0:$PORT`
   - **Root Directory:** *(leave blank)*
4. **Environment variables** (Dashboard → Environment) — copy from `.env.example`:
   - `FLASK_SECRET_KEY`, `OTP_SECRET_KEY` (32+ random chars each)
   - `ADMIN_EMAIL`, `ADMIN_NAME`, `ADMIN_PASSWORD`
   - `DATABASE_URL` — leave unset for SQLite, or paste a Postgres URL (e.g. Render Postgres / Neon / Supabase)
   - `RAZORPAY_*` only if you want online payments (COD works without them)
5. **Create Web Service** → wait for deploy → open your `*.onrender.com` URL.

> ⚠️ SQLite on free hosts is **ephemeral** (data resets on redeploy/restart). For persistent data, use Postgres via `DATABASE_URL`.

**Railway / Fly.io / VPS:** same idea — install `requirements.txt`, set the env vars above, run `gunicorn app:app`. The app already binds `0.0.0.0:$PORT` when run via `app.py` / `run.py` logic.

### Option C — Vercel static preview

Vercel serves the same storefront preview as GitHub Pages. It does **not** start Flask or access a database, so it works without environment variables. Use a Python host instead if you need cart, checkout, login, admin, or payment features.

---

## 3. CI — automatic checks (GitHub Actions)

**Workflow:** [`.github/workflows/ci.yml`](.github/workflows/ci.yml)

Runs on every push & pull request to `master`:

- Installs `requirements.txt` (Python 3.11 & 3.12)
- Byte-compiles all Python files (catches syntax errors)
- Verifies `from app import app` imports cleanly
- Runs `python -m unittest discover tests` when a `tests/` folder exists

View results under **GitHub repo → Actions**.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| Pages workflow fails: "pages not enabled" / 404 | Settings → Pages → Source = **GitHub Actions**, then re-run the workflow from `master`. |
| Workflow never runs | It only triggers on `master`. Merge your branch to `master` first, or use **Actions → Run workflow**. |
| Images broken on Pages | Paths must be **relative** (`static/...`, not `/static/...`) — the preview page already does this. Don't use absolute `/static/...` links. |
| Flask app won't start on Render | Check **Logs**; usually a missing `FLASK_SECRET_KEY` / `ADMIN_*` env var. |
| Vercel still shows `FUNCTION_INVOCATION_FAILED` | Confirm the active deployment uses the static-only `vercel.json` from `master`, with no old Flask function or rewrite in its deployment settings, then redeploy. |
| Need persistent orders, users, or product uploads | Deploy the Flask backend to a Python host and use persistent PostgreSQL/storage; static hosting has no database or server-side features. |
