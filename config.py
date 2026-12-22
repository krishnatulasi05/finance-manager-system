import os

from dotenv import load_dotenv

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Load local development settings before Config reads environment variables.
# `.env` is ignored by Git, so credentials never need to be committed.
load_dotenv(os.path.join(BASE_DIR, ".env"))


class Config:
    """Base configuration for the Finance Manager app."""

    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-in-production")

    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", f"sqlite:///{os.path.join(BASE_DIR, 'instance', 'database.db')}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    EXPORT_FOLDER = os.path.join(BASE_DIR, "exports")
    UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "images", "receipts")

    # Default currency symbol used across templates
    CURRENCY_SYMBOL = "₹"

    WTF_CSRF_ENABLED = True

    # SMTP settings for password-reset OTP emails. Configure these as
    # environment variables in production.
    MAIL_SERVER = os.environ.get("MAIL_SERVER")
    MAIL_PORT = int(os.environ.get("MAIL_PORT", "587"))
    MAIL_USERNAME = os.environ.get("MAIL_USERNAME")
    MAIL_PASSWORD = os.environ.get("MAIL_PASSWORD")
    MAIL_USE_TLS = os.environ.get("MAIL_USE_TLS", "true").lower() == "true"
    MAIL_FROM = os.environ.get("MAIL_FROM", MAIL_USERNAME or "no-reply@finance-manager.local")

    # Categories used throughout the app
    INCOME_CATEGORIES = ["Salary", "Freelancing", "Business", "Investment", "Others"]
    EXPENSE_CATEGORIES = [
        "Food", "Shopping", "Transport", "Rent", "Medical", "Electricity",
        "Water", "Internet", "Fuel", "Entertainment", "Education", "EMI",
        "Travel", "Others",
    ]
    PAYMENT_METHODS = ["Cash", "Card", "UPI", "Net Banking", "Wallet", "Others"]
