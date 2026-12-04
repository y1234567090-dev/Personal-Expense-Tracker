
from database import connect_db


def add_transaction(transaction_type, title, category, amount, date):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO transactions (type, title, category, amount, date)
        VALUES (?, ?, ?, ?, ?)
    """, (transaction_type, title, category, amount, date))

    conn.commit()
    conn.close()

    print("Transaction added successfully!")


def view_transactions():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM transactions")
    records = cursor.fetchall()

    conn.close()
    return records
