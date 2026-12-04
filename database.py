
import sqlite3

# Connect to database
def connect_db():
    conn = sqlite3.connect("database.db")
    return conn


# Create database tables
def create_tables():

    conn = connect_db()
    cursor = conn.cursor()

    # Transactions table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT NOT NULL,
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            date TEXT NOT NULL
        )
    """)

    # Budget table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS budget (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            month TEXT NOT NULL UNIQUE,
            amount REAL NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Test database
if __name__ == "__main__":
    create_tables()
    print("Database created successfully!")
