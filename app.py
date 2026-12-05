import os
from datetime import date
from flask import Flask, render_template, request, redirect, url_for, flash

from database import create_tables
from expense import add_transaction
from budget import set_budget, get_budget, remaining_budget
from reports import get_monthly_summary, get_all_transactions

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "local-development-key-change-before-deployment")

create_tables()


def valid_month(value):
    try:
        date.fromisoformat(value + "-01")
        return True
    except (TypeError, ValueError):
        return False


@app.route("/", methods=["GET"])
def index():
    month = request.args.get("month", date.today().strftime("%Y-%m"))
    if not valid_month(month):
        month = date.today().strftime("%Y-%m")

    summary = get_monthly_summary(month)
    transactions = [
        row for row in get_all_transactions()
        if str(row[5]).startswith(month)
    ]

    return render_template(
        "index.html",
        month=month,
        summary=summary,
        budget=get_budget(month),
        remaining=remaining_budget(month),
        transactions=transactions,
    )


@app.route("/add", methods=["POST"])
def add():
    transaction_type = request.form.get("type", "")
    title = request.form.get("title", "").strip()
    category = request.form.get("category", "").strip()
    amount_text = request.form.get("amount", "").strip()
    transaction_date = request.form.get("date", "").strip()

    try:
        amount = float(amount_text)
        date.fromisoformat(transaction_date)
        if transaction_type not in ("Income", "Expense"):
            raise ValueError
        if not title or not category or amount <= 0:
            raise ValueError
    except (TypeError, ValueError):
        flash("Enter a valid type, title, category, date and positive amount.", "error")
        return redirect(url_for("index"))

    add_transaction(transaction_type, title, category, amount, transaction_date)
    flash("Transaction added successfully.", "success")
    return redirect(url_for("index", month=transaction_date[:7]))


@app.route("/budget", methods=["POST"])
def save_budget():
    month = request.form.get("month", "").strip()
    amount_text = request.form.get("amount", "").strip()

    try:
        if not valid_month(month):
            raise ValueError
        amount = float(amount_text)
        if amount <= 0:
            raise ValueError
    except (TypeError, ValueError):
        flash("Enter a valid month and a positive budget amount.", "error")
        return redirect(url_for("index"))

    set_budget(month, amount)
    flash("Monthly budget saved.", "success")
    return redirect(url_for("index", month=month))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", 5000)), debug=True)
