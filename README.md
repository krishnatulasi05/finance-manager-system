# Finance Manager (Flask)

A full-stack personal finance management web app built with Flask, SQLAlchemy,
Flask-Login, Flask-WTF, Chart.js, ReportLab, and OpenPyXL.

## Features
- User registration/login/logout (hashed passwords via Flask-Login)
- Dashboard with balance, income, expense, savings summary + Chart.js graphs
  (pie/doughnut, bar, line)
- Income & expense CRUD, with categories and optional receipt image upload
- Monthly budget planner with used/remaining/percentage + "budget exceeded" alerts
- Savings goals with progress bars and "goal achieved" notification
- Transaction history with search, filter (type/category/date), and sort
- Reports (daily/weekly/monthly/yearly) with PDF and Excel export
- Profile page (username/email/currency) + password change
- Dark mode toggle in Settings

## Project Structure
```
finance_manager/
├── app.py                 # App factory & entry point
├── config.py               # Configuration (DB URI, categories, etc.)
├── extensions.py           # db, login_manager instances
├── models.py                # User, Income, Expense, Budget, Saving
├── forms.py                 # Flask-WTF forms
├── routes/
│   ├── auth.py              # register/login/logout
│   ├── main.py               # index + dashboard
│   ├── income.py             # income CRUD
│   ├── expense.py            # expense CRUD (+ receipt upload)
│   ├── budget.py             # budget planner
│   ├── savings.py            # savings goals
│   ├── transactions.py       # history/search/filter/sort
│   ├── reports.py            # reports + PDF/Excel export
│   └── profile.py            # profile & settings
├── utils/
│   ├── helpers.py             # totals, chart-data, budget-status calculations
│   └── export.py              # ReportLab PDF + OpenPyXL Excel generation
├── templates/                 # Jinja2 templates (Bootstrap 5)
├── static/css/style.css
├── static/js/chart.js
├── exports/                   # (scratch folder, not used directly — exports stream via send_file)
└── requirements.txt
```

## Setup

```bash
cd finance_manager
python3 -m venv venv
source venv/bin/activate        # venv\Scripts\activate on Windows
pip install -r requirements.txt
python app.py
```

### Password-reset email (Gmail)

Copy `.env.example` to `.env`, then replace its placeholder values with your
Gmail address and a newly generated Gmail **App Password**. The app loads this
file at startup, and `.env` is excluded from Git. Restart the Flask server
after changing these values.

The app runs at `http://127.0.0.1:5000`. The SQLite database (`instance/database.db`)
and tables are created automatically on first run.

## Notes / Next Steps
- `SECRET_KEY` should be set via environment variable in production.
- The "Additional Features" list from the spec (dark mode ✅ implemented,
  currency selection ✅ implemented, multiple bank accounts, UPI tracking,
  recurring expenses, bill reminders, EMI/investment/loan trackers, QR codes)
  can be added as new models + blueprints following the same pattern used
  for `Income`/`Expense`/`Budget`/`Saving`.
- For MySQL instead of SQLite, just change `SQLALCHEMY_DATABASE_URI` in `config.py`.
