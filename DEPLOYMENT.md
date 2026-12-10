# COSTUME STORE — Deployment Guide

This repo has **two different deployments**. Pick the one you need:

| | GitHub Pages (this repo's Actions) | Full Flask app |
|---|---|---|
| What you get | Static preview: landing page + catalogue images | Working store: cart, checkout, login, admin, Razorpay, DB |
| Hosts static files? | ✅ Yes | ✅ Yes |
| Runs Python / Flask / SQLite? | ❌ No — GitHub Pages cannot run Python | ✅ Yes |
| Best for | Portfolio / demo link / showcasing the design | Real sales, testing checkout & admin |

---

## 1. GitHub Pages — static preview (GitHub Actions)

**Workflow:** [`.github/workflows/pages.yml`](.github/workflows/pages.yml)
**Source:** [`pages/index.html`](pages/index.html) + [`static/`](static/) (real CSS & images)
**Live URL (after setup):** `https://rukshathbegum262003-ops.github.io/COSTUME_STORE/`

### One-time setup (2 minutes)

1. Merge the workflow to the default branch **`master`** (GitHub Pages Actions only deploy from the default branch).
2. Go to **GitHub repo → Settings → Pages → Build and deployment → Source: `GitHub Actions`**.
   - The workflow's `configure-pages` step also enables this automatically on its first run from `master`.
3. Go to **Actions → "Deploy to GitHub Pages" → Run workflow** (or push to `master`).
4. Wait ~1–2 minutes, then open the live URL above.

### How it works

```
push to master
  → checkout
  → configure-pages
  → build _site/  (pages/index.html + static/ + .nojekyll)
  → upload-pages-artifact
  → deploy-pages  → https://rukshathbegum262003-ops.github.io/COSTUME_STORE/
```

Every push to `master` re-deploys automatically. You can also re-run manually from the Actions tab (`workflow_dispatch`).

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

### Option C — Deploy the full Flask app to Vercel

This repo includes `api/index.py` as Vercel's WSGI entrypoint and `vercel.json` for routing. Vercel's function filesystem is read-only, so the build copies storefront assets into its static output and uploads use `/tmp` (temporary only).

1. In Vercel, import this GitHub repository and leave **Root Directory** at the repository root.
2. Set these **Project → Settings → Environment Variables** for the environments you use (Production, and Preview if needed):
   - `FLASK_SECRET_KEY` — strong random value, at least 32 characters (generate with `python -c "import secrets; print(secrets.token_hex(32))"`).
   - `DATABASE_URL` — PostgreSQL URL from a persistent hosted database. Vercel's function storage is not persistent; SQLite is not supported in production.
   - `OTP_SECRET_KEY` — strong random value for OTP signing.
   - `ADMIN_EMAIL`, `ADMIN_NAME`, `ADMIN_PASSWORD` — initial admin provisioning credentials.
   - Optional: payment and email variables from `.env.example`.
3. Redeploy the latest commit. `/health` should return JSON with `status: healthy`.

The app now treats Vercel as production automatically. If required variables are missing or invalid, startup deliberately fails with a specific configuration error; inspect **Vercel → Deployments → latest → Functions → Runtime Logs** for it. Product uploads written to `/tmp` are ephemeral; use durable object storage before relying on uploads in production.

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
| Vercel shows `FUNCTION_INVOCATION_FAILED` | Check **Deployments → latest → Functions → Runtime Logs** for the underlying exception; confirm `FLASK_SECRET_KEY`, PostgreSQL `DATABASE_URL`, and `OTP_SECRET_KEY` are configured, then redeploy. |
| Data disappears after redeploy | Use a persistent PostgreSQL `DATABASE_URL`; serverless/local SQLite and Vercel `/tmp` uploads are ephemeral. |
