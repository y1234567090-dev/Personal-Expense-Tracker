
from database import connect_db


def set_budget(month, amount):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO budget (month, amount)
        VALUES (?, ?)
    """, (month, amount))

    conn.commit()
    conn.close()

    print("Monthly budget saved successfully!")


def get_budget(month):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT amount FROM budget WHERE month = ?",
        (month,)
    )

    result = cursor.fetchone()
    conn.close()

    if result:
        return result[0]

    return 0


def get_monthly_expenses(month):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(amount) FROM transactions
        WHERE type = 'Expense' AND date LIKE ?
    """, (month + "%",))

    result = cursor.fetchone()
    conn.close()

    return result[0] if result[0] else 0


def remaining_budget(month):
    budget = get_budget(month)
    expenses = get_monthly_expenses(month)

    return budget - expenses
