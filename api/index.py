"""Vercel serverless entrypoint for the Flask application."""

from pathlib import Path
import sys

# Make the repository root (where app.py and the other modules live)
# importable when Vercel loads this function from the api/ directory.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app import app  # noqa: E402 — configure the project import path first

# Vercel's Python runtime serves this WSGI application.
