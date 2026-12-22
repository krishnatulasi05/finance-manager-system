import os
from datetime import timezone
from zoneinfo import ZoneInfo
from flask import Flask
from flask_wtf import CSRFProtect
from sqlalchemy import inspect, text

from config import Config
from extensions import db, login_manager
from models import User


def ensure_user_columns():
    """Add user fields to existing SQLite databases without losing user data."""
    columns = {column["name"] for column in inspect(db.engine).get_columns("users")}
    required_columns = {
        "phone_number": "VARCHAR(20)",
        "age": "INTEGER",
        "gender": "VARCHAR(30)",
        "profession": "VARCHAR(120)",
        "reset_otp_hash": "VARCHAR(255)",
        "reset_otp_expires": "DATETIME",
    }
    for name, column_type in required_columns.items():
        if name not in columns:
            db.session.execute(text(f"ALTER TABLE users ADD COLUMN {name} {column_type}"))
    db.session.commit()


def ensure_transaction_columns():
    """Add timestamps to existing transaction tables without losing data."""
    for table_name in ("income", "expenses"):
        columns = {column["name"] for column in inspect(db.engine).get_columns(table_name)}
        if "created_at" not in columns:
            db.session.execute(text(f"ALTER TABLE {table_name} ADD COLUMN created_at DATETIME"))
    db.session.commit()


def ensure_saving_columns():
    """Add savings-goal timestamps to existing databases without losing data."""
    columns = {column["name"] for column in inspect(db.engine).get_columns("savings")}
    if "created_at" not in columns:
        db.session.execute(text("ALTER TABLE savings ADD COLUMN created_at DATETIME"))
    db.session.commit()


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    

    os.makedirs(os.path.join(app.root_path, "instance"), exist_ok=True)
    os.makedirs(app.config["EXPORT_FOLDER"], exist_ok=True)
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    db.init_app(app)
    login_manager.init_app(app)
    CSRFProtect(app)

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    # Register blueprints
    from routes.auth import auth_bp
    from routes.main import main_bp
    from routes.income import income_bp
    from routes.expense import expense_bp
    from routes.budget import budget_bp
    from routes.savings import savings_bp
    from routes.transactions import transactions_bp
    from routes.reports import reports_bp
    from routes.profile import profile_bp
    from routes.payment import payment_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(income_bp)
    app.register_blueprint(expense_bp)
    app.register_blueprint(budget_bp)
    app.register_blueprint(savings_bp)
    app.register_blueprint(transactions_bp)
    app.register_blueprint(reports_bp)
    app.register_blueprint(profile_bp)
    app.register_blueprint(payment_bp)

    # Make currency symbol and current year available in every template
    @app.context_processor
    def inject_globals():
        from datetime import date
        from flask_login import current_user
        currency = current_user.currency if getattr(current_user, "is_authenticated", False) else app.config["CURRENCY_SYMBOL"]
        return {"currency": currency, "current_year": date.today().year}

    @app.template_filter("india_time")
    def india_time(value):
        """Convert UTC timestamps stored in the database to the app's local time."""
        if value is None:
            return None
        return value.replace(tzinfo=timezone.utc).astimezone(ZoneInfo("Asia/Kolkata"))

    with app.app_context():
        db.create_all()
        ensure_user_columns()
        ensure_transaction_columns()
        ensure_saving_columns()

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
