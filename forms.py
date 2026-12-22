from datetime import date

from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import (
    StringField, PasswordField, FloatField, SelectField, DateField,
    TextAreaField, SubmitField, IntegerField,
)
from wtforms.validators import DataRequired, Email, EqualTo, Length, NumberRange, Optional, Regexp

from config import Config


class RegisterForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(min=3, max=80)])
    email = StringField("Email", validators=[DataRequired(), Email()])
    phone_number = StringField(
        "Phone Number",
        validators=[DataRequired(), Regexp(r"^[0-9+() -]{7,20}$", message="Enter a valid phone number.")],
    )
    age = IntegerField("Age", validators=[DataRequired(), NumberRange(min=13, max=120)])
    gender = SelectField(
        "Gender",
        choices=[("", "Select gender"), ("Female", "Female"), ("Male", "Male"), ("Non-binary", "Non-binary"), ("Prefer not to say", "Prefer not to say")],
        validators=[DataRequired()],
    )
    profession = StringField("Job / Profession", validators=[DataRequired(), Length(max=120)])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField(
        "Confirm Password", validators=[DataRequired(), EqualTo("password", message="Passwords must match")]
    )
    submit = SubmitField("Register")


class LoginForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired()])
    remember = SelectField("Remember Me", choices=[("yes", "Yes"), ("no", "No")], default="no")
    submit = SubmitField("Login")


class ForgotPasswordForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()])
    submit = SubmitField("Send OTP")


class ResetPasswordForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()])
    otp = StringField("Verification OTP", validators=[DataRequired(), Length(min=6, max=6)])
    new_password = PasswordField("New Password", validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField(
        "Confirm New Password",
        validators=[DataRequired(), EqualTo("new_password", message="Passwords must match")],
    )
    submit = SubmitField("Reset Password")


class IncomeForm(FlaskForm):
    title = StringField("Title", validators=[DataRequired(), Length(max=120)])
    category = SelectField("Category", choices=[(c, c) for c in Config.INCOME_CATEGORIES])
    amount = FloatField("Amount", validators=[DataRequired(), NumberRange(min=0.01)])
    date = DateField("Date", default=date.today, validators=[DataRequired()])
    description = TextAreaField("Description", validators=[Optional(), Length(max=500)])
    submit = SubmitField("Save Income")


class ExpenseForm(FlaskForm):
    title = StringField("Title", validators=[DataRequired(), Length(max=120)])
    category = SelectField("Category", choices=[(c, c) for c in Config.EXPENSE_CATEGORIES])
    amount = FloatField("Amount", validators=[DataRequired(), NumberRange(min=0.01)])
    payment_method = SelectField("Payment Method", choices=[(p, p) for p in Config.PAYMENT_METHODS])
    date = DateField("Date", default=date.today, validators=[DataRequired()])
    description = TextAreaField("Notes", validators=[Optional(), Length(max=500)])
    receipt = FileField("Receipt Image", validators=[Optional(), FileAllowed(["jpg", "jpeg", "png"], "Images only!")])
    submit = SubmitField("Save Expense")


class BudgetForm(FlaskForm):
    category = SelectField("Category", choices=[(c, c) for c in Config.EXPENSE_CATEGORIES])
    budget = FloatField("Budget Amount", validators=[DataRequired(), NumberRange(min=0.01)])
    month = SelectField("Month", choices=[(str(i), date(2024, i, 1).strftime("%B")) for i in range(1, 13)])
    year = IntegerField("Year", validators=[DataRequired(), NumberRange(min=2000, max=2100)])
    submit = SubmitField("Set Budget")


class SavingForm(FlaskForm):
    goal = StringField("Goal Name", validators=[DataRequired(), Length(max=120)])
    target_amount = FloatField("Target Amount", validators=[DataRequired(), NumberRange(min=0.01)])
    saved_amount = FloatField("Already Saved", validators=[Optional(), NumberRange(min=0)], default=0)
    deadline = DateField("Deadline", validators=[Optional()])
    submit = SubmitField("Save Goal")


class ProfileForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(min=3, max=80)])
    email = StringField("Email", validators=[DataRequired(), Email()])
    currency = SelectField("Currency", choices=[("₹", "INR (₹)"), ("$", "USD ($)"), ("€", "EUR (€)"), ("£", "GBP (£)")])
    submit = SubmitField("Update Profile")


class ChangePasswordForm(FlaskForm):
    current_password = PasswordField("Current Password", validators=[DataRequired()])
    new_password = PasswordField("New Password", validators=[DataRequired(), Length(min=6)])
    confirm_new_password = PasswordField(
        "Confirm New Password", validators=[DataRequired(), EqualTo("new_password", message="Passwords must match")]
    )
    submit = SubmitField("Change Password")
