
from database import connect_db


def get_monthly_summary(month):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            SUM(CASE WHEN type = 'Income' THEN amount ELSE 0 END),
            SUM(CASE WHEN type = 'Expense' THEN amount ELSE 0 END)
        FROM transactions
        WHERE date LIKE ?
    """, (month + "%",))

    result = cursor.fetchone()
    conn.close()

    income = result[0] if result[0] else 0
    expenses = result[1] if result[1] else 0

    return {
        "income": income,
        "expenses": expenses,
        "savings": income - expenses
    }


def get_category_summary(month):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT category, SUM(amount)
        FROM transactions
        WHERE type = 'Expense' AND date LIKE ?
        GROUP BY category
    """, (month + "%",))

    records = cursor.fetchall()
    conn.close()

    return records


def get_all_transactions():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM transactions ORDER BY date DESC")

    records = cursor.fetchall()
    conn.close()

    return records
