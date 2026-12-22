from datetime import datetime, date

from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

from extensions import db


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone_number = db.Column(db.String(20))
    age = db.Column(db.Integer)
    gender = db.Column(db.String(30))
    profession = db.Column(db.String(120))
    password = db.Column(db.String(255), nullable=False)
    reset_otp_hash = db.Column(db.String(255))
    reset_otp_expires = db.Column(db.DateTime)
    currency = db.Column(db.String(10), default="₹")
    dark_mode = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    incomes = db.relationship("Income", backref="user", lazy=True, cascade="all, delete-orphan")
    expenses = db.relationship("Expense", backref="user", lazy=True, cascade="all, delete-orphan")
    budgets = db.relationship("Budget", backref="user", lazy=True, cascade="all, delete-orphan")
    savings = db.relationship("Saving", backref="user", lazy=True, cascade="all, delete-orphan")

    def set_password(self, raw_password):
        self.password = generate_password_hash(raw_password)

    def check_password(self, raw_password):
        return check_password_hash(self.password, raw_password)

    def __repr__(self):
        return f"<User {self.username}>"


class Income(db.Model):
    __tablename__ = "income"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    title = db.Column(db.String(120), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    date = db.Column(db.Date, default=date.today, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    description = db.Column(db.Text)

    def __repr__(self):
        return f"<Income {self.title} {self.amount}>"


class Expense(db.Model):
    __tablename__ = "expenses"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    title = db.Column(db.String(120), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    payment_method = db.Column(db.String(50), default="Cash")
    date = db.Column(db.Date, default=date.today, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    description = db.Column(db.Text)
    receipt_image = db.Column(db.String(255))  # filename of uploaded receipt

    def __repr__(self):
        return f"<Expense {self.title} {self.amount}>"


class PaymentDraft(db.Model):
    """A scanned UPI payment awaiting the user's payment confirmation."""
    __tablename__ = "payment_drafts"

    id = db.Column(db.Integer, primary_key=True)
    token = db.Column(db.String(32), unique=True, nullable=False, index=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    upi_uri = db.Column(db.String(2048), nullable=False)
    payee_vpa = db.Column(db.String(320), nullable=False)
    merchant_name = db.Column(db.String(120), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    note = db.Column(db.String(500))
    status = db.Column(db.String(20), nullable=False, default="pending")
    expense_id = db.Column(db.Integer, db.ForeignKey("expenses.id"))
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


class Budget(db.Model):
    __tablename__ = "budgets"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    budget = db.Column(db.Float, nullable=False)
    month = db.Column(db.Integer, nullable=False)   # 1-12
    year = db.Column(db.Integer, nullable=False)

    __table_args__ = (
        db.UniqueConstraint("user_id", "category", "month", "year", name="uix_budget_period"),
    )

    def __repr__(self):
        return f"<Budget {self.category} {self.budget} {self.month}/{self.year}>"


class Saving(db.Model):
    __tablename__ = "savings"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    goal = db.Column(db.String(120), nullable=False)
    target_amount = db.Column(db.Float, nullable=False)
    saved_amount = db.Column(db.Float, default=0.0)
    deadline = db.Column(db.Date)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    contributions = db.relationship("SavingContribution", backref="saving", lazy=True, cascade="all, delete-orphan")

    @property
    def remaining(self):
        return max(self.target_amount - self.saved_amount, 0)

    @property
    def percentage(self):
        if self.target_amount <= 0:
            return 0
        return min(round((self.saved_amount / self.target_amount) * 100, 1), 100)

    def __repr__(self):
        return f"<Saving {self.goal} {self.saved_amount}/{self.target_amount}>"


class SavingContribution(db.Model):
    """An individual amount added to a savings goal."""
    __tablename__ = "saving_contributions"

    id = db.Column(db.Integer, primary_key=True)
    saving_id = db.Column(db.Integer, db.ForeignKey("savings.id"), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
