import os
import re
from datetime import timedelta

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
# Keep any runtime-created files out of Vercel's read-only deployment bundle.
INSTANCE_DIR = (
    os.path.join(os.environ.get('TMPDIR', '/tmp'), 'costume-store')
    if os.environ.get('VERCEL')
    else os.path.join(BASE_DIR, 'instance')
)
os.makedirs(INSTANCE_DIR, exist_ok=True)
DEFAULT_SQLITE_DB = os.path.join(INSTANCE_DIR, 'costume_store.db').replace('\\', '/')
DEFAULT_SQLITE_URI = f"sqlite:///{DEFAULT_SQLITE_DB}"

def parse_bool(val, default=False):
    """Safely parse boolean configuration flags from environment variables or dictionaries."""
    if val is None:
        return default
    if isinstance(val, bool):
        return val
    s = str(val).strip().lower()
    if s in ('true', '1', 'yes', 't', 'y', 'enabled'):
        return True
    if s in ('false', '0', 'no', 'f', 'n', 'disabled'):
        return False
    return default

class Config:
    """Base application configuration."""
    SECRET_KEY = os.environ.get('FLASK_SECRET_KEY', '').strip()
    OTP_SECRET_KEY = os.environ.get('OTP_SECRET_KEY', '').strip()
    
    # Database Configuration (PostgreSQL or local SQLite fallback in instance/)
    raw_db_url = os.environ.get('DATABASE_URL')
    if raw_db_url and raw_db_url.strip():
        db_url = raw_db_url.strip()
        if db_url.startswith('postgres://'):
            db_url = db_url.replace('postgres://', 'postgresql://', 1)
        elif db_url.startswith('sqlite:///'):
            path_part = db_url[len('sqlite:///'):]
            if not os.path.isabs(path_part) and not path_part.startswith('/'):
                abs_db_path = os.path.abspath(os.path.join(BASE_DIR, path_part)).replace('\\', '/')
                db_url = f"sqlite:///{abs_db_path}"
    else:
        db_url = DEFAULT_SQLITE_URI
    SQLALCHEMY_DATABASE_URI = db_url
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Uploads & File Management
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB max upload
    # Vercel's function bundle is read-only. Its /tmp directory is writable but
    # ephemeral, so uploads survive only for the lifetime of that function
    # instance; production deployments needing persistent uploads should use
    # object storage.
    if os.environ.get('VERCEL'):
        UPLOAD_FOLDER = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'costume-store-uploads')
    else:
        UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static', 'uploads', 'products')
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp', 'gif'}

    # Session Configuration
    PERMANENT_SESSION_LIFETIME = timedelta(days=7)
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    SESSION_COOKIE_SECURE = False

    # Razorpay Payment Gateway Credentials (Defaults strictly to Test Mode)
    RAZORPAY_MODE = os.environ.get('RAZORPAY_MODE', 'test').strip().lower()
    RAZORPAY_KEY_ID = os.environ.get('RAZORPAY_KEY_ID', '').strip()
    RAZORPAY_KEY_SECRET = os.environ.get('RAZORPAY_KEY_SECRET', '').strip()
    RAZORPAY_WEBHOOK_SECRET = os.environ.get('RAZORPAY_WEBHOOK_SECRET', '').strip()

    # SMTP / Mail Server Configuration
    MAIL_SERVER = (os.environ.get('MAIL_SERVER') or os.environ.get('SMTP_HOST') or 'smtp.gmail.com').strip()
    MAIL_PORT = int(os.environ.get('MAIL_PORT') or os.environ.get('SMTP_PORT') or '587')
    MAIL_USE_TLS = parse_bool(os.environ.get('MAIL_USE_TLS') if os.environ.get('MAIL_USE_TLS') is not None else os.environ.get('SMTP_USE_TLS'), default=True)
    MAIL_USE_SSL = parse_bool(os.environ.get('MAIL_USE_SSL') if os.environ.get('MAIL_USE_SSL') is not None else os.environ.get('SMTP_USE_SSL'), default=False)
    MAIL_USERNAME = (os.environ.get('MAIL_USERNAME') or os.environ.get('SMTP_USERNAME') or '').strip()
    MAIL_PASSWORD = (os.environ.get('MAIL_PASSWORD') or os.environ.get('SMTP_PASSWORD') or '').strip()
    MAIL_DEFAULT_SENDER = (os.environ.get('MAIL_DEFAULT_SENDER') or os.environ.get('SMTP_FROM') or os.environ.get('MAIL_USERNAME') or '').strip()
    MAIL_ENABLED = parse_bool(os.environ.get('MAIL_ENABLED'), default=False)
    MAIL_ADMIN_NOTIFICATION_EMAIL = (os.environ.get('MAIL_ADMIN_NOTIFICATION_EMAIL') or os.environ.get('SMTP_ADMIN_EMAIL') or '').strip()

    # Backward compatibility aliases
    SMTP_HOST = MAIL_SERVER
    SMTP_PORT = MAIL_PORT
    SMTP_USERNAME = MAIL_USERNAME
    SMTP_PASSWORD = MAIL_PASSWORD
    SMTP_FROM = MAIL_DEFAULT_SENDER
    SMTP_ADMIN_EMAIL = MAIL_ADMIN_NOTIFICATION_EMAIL
    SMTP_USE_SSL = MAIL_USE_SSL
    SMTP_USE_TLS = MAIL_USE_TLS

    # Administrator Environment Configuration (synchronized securely on startup)
    ADMIN_EMAIL = os.environ.get('ADMIN_EMAIL', '').strip().lower()
    ADMIN_NAME = (os.environ.get('ADMIN_NAME') or 'Store Administrator').strip()
    ADMIN_PASSWORD = (os.environ.get('ADMIN_PASSWORD') or os.environ.get('ADMIN_PASSWROD') or '').strip()


class DevelopmentConfig(Config):
    DEBUG = True
    SESSION_COOKIE_SECURE = False


class ProductionConfig(Config):
    DEBUG = False
    SESSION_COOKIE_SECURE = True  # Enforce HTTPS in production
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'

    # Production secrets: NO default fallback to insecure development keys
    SECRET_KEY = os.environ.get('FLASK_SECRET_KEY')

    # Normalize PostgreSQL URL if provided
    raw_db_url = os.environ.get('DATABASE_URL', '').strip()
    if raw_db_url.startswith('postgres://'):
        raw_db_url = raw_db_url.replace('postgres://', 'postgresql://', 1)
    SQLALCHEMY_DATABASE_URI = raw_db_url

    @classmethod
    def validate(cls, database_url=None, secret_key=None):
        """Validate production configuration and fail fast if critical credentials or database are missing."""
        errors = []

        # 1. Secret Key validation
        secret = (secret_key if secret_key is not None else os.environ.get('FLASK_SECRET_KEY', '')).strip()
        if not secret:
            errors.append(
                "FLASK_SECRET_KEY environment variable is missing. A cryptographically secure random key (>= 32 chars) is required."
            )
        elif len(secret) < 32:
            errors.append(
                f"FLASK_SECRET_KEY is too short ({len(secret)} characters). Cryptographically secure production keys must be at least 32 characters."
            )
        elif any(bad in secret.lower() for bad in ['dev', 'placeholder', 'change', 'secret', 'default', 'test', 'replace']):
            errors.append(
                "FLASK_SECRET_KEY contains insecure default/placeholder words. Generate a true high-entropy cryptographic secret."
            )
        elif len(set(secret)) < 10:
            errors.append(
                "FLASK_SECRET_KEY has insufficient character variety (low entropy). Use a cryptographically generated string."
            )

        # 2. PostgreSQL Database URL validation
        db_url = (database_url if database_url is not None else os.environ.get('DATABASE_URL', '')).strip()
        if not db_url:
            errors.append(
                "DATABASE_URL is missing in production. A PostgreSQL connection URL is required (e.g. postgresql://user:pass@host/dbname)."
            )
        else:
            # Check scheme
            scheme = db_url.split('://')[0].lower() if '://' in db_url else ''
            if scheme in {'sqlite', 'sqlite3'}:
                errors.append(
                    "DATABASE_URL points to SQLite. Production mode strictly prohibits SQLite fallback to guarantee data persistence; "
                    "PostgreSQL is required."
                )
            elif scheme not in {'postgresql', 'postgres', 'postgresql+psycopg2'}:
                errors.append(
                    f"DATABASE_URL uses unsupported database scheme '{scheme}'. Only PostgreSQL is supported in production "
                    "(e.g., postgresql://username:password@hostname:5432/dbname)."
                )

        if errors:
            formatted_errors = "\n  - " + "\n  - ".join(errors)
            raise RuntimeError(
                f"\n[CRITICAL PRODUCTION SECURITY ERROR]\n"
                f"Production startup failed due to configuration validation errors:{formatted_errors}\n"
                f"Please configure strong environment variables in your deployment dashboard (e.g. Render Dashboard)."
            )


class TestingConfig(Config):
    TESTING = True
    SECRET_KEY = os.environ.get('FLASK_SECRET_KEY') or 'testing-ephemeral-secret-key-32-chars-fixed!'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False
    SESSION_COOKIE_SECURE = False


def get_config():
    """Select appropriate configuration class based on environment.

    Vercel is treated as production even if FLASK_ENV was not explicitly set,
    so missing PostgreSQL/secrets fail fast with actionable validation errors
    rather than silently falling back to ephemeral SQLite.
    """
    env = os.environ.get('FLASK_ENV', '').lower()
    is_render = bool(os.environ.get('RENDER'))
    is_vercel = bool(os.environ.get('VERCEL'))
    if env == 'production' or is_render or is_vercel:
        ProductionConfig.validate()
        return ProductionConfig
    elif env == 'testing':
        return TestingConfig

    # Development mode validation: require high-entropy FLASK_SECRET_KEY, reject known defaults
    secret = (os.environ.get('FLASK_SECRET_KEY') or '').strip()
    if not secret:
        raise RuntimeError(
            "FLASK_SECRET_KEY environment variable is required. "
            "Please configure a cryptographically secure 32-byte secret in your local .env file."
        )
    predictable_defaults = {
        'dev-costume-store-secret-key-change-in-prod',
        'dev-costume-store-local-secret-key-32-chars-minimum',
        'secret', 'changeme', 'admin123', 'password'
    }
    if secret.lower() in predictable_defaults or len(secret) < 32:
        raise RuntimeError(
            "FLASK_SECRET_KEY is insecure, predictable, or shorter than 32 characters. "
            "Please generate a secure cryptographic secret (e.g. secrets.token_hex(32))."
        )

    return DevelopmentConfig
