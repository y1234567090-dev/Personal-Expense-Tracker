# Personal Expense and Budget Tracker

A beginner-friendly personal finance tracker built with Python, Flask and SQLite.

## Features
- Add income and expense transactions
- Categorize transactions
- View monthly income, expenses and savings
- Set a monthly budget
- See remaining budget
- Filter transaction history by month

## Project structure
- `app.py`: Flask web application and routes
- `database.py`: SQLite connection and table creation
- `expense.py`: transaction operations
- `budget.py`: monthly budget calculations
- `reports.py`: monthly summaries and transaction reports
- `templates/index.html`: browser interface
- `static/style.css`: page styling

## Run locally (Windows PowerShell)
1. Install Python 3.
2. Open this project folder in a terminal.
3. Create a virtual environment: `py -m venv .venv`
4. Activate it: `.venv\Scripts\activate`
5. Install packages: `pip install -r requirements.txt`
6. Start the app: `python app.py`
7. Visit `http://127.0.0.1:5000`

The SQLite database is created as `database.db` in the project folder by default.
Set the `DB_PATH` environment variable to choose another database file location.

## Azure deployment notes
- Deploy this repository to a Linux Python App Service.
- Set the startup command to: `gunicorn --bind=0.0.0.0 --timeout 600 app:app`
- Configure `SECRET_KEY` as an App Service application setting.
- Configure `DB_PATH` to a persistent mounted storage path supported by the selected hosting plan.
- Do not commit secrets or real personal financial data to GitHub.

SQLite is suitable for a simple learning project. For production or multiple concurrent users, use a managed database such as Azure Database for PostgreSQL and configure backups.
