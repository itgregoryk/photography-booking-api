import sqlite3

def get_connection():
    return sqlite3.connect("bookings.db")


def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS bookings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        date TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_booking(name, email, date):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO bookings (name, email, date) VALUES (?, ?, ?)",
        (name, email, date)
    )

    conn.commit()
    conn.close()


def check_date_exists(date):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM bookings WHERE date = ?",
        (date,)
    )

    result = cursor.fetchone()
    conn.close()

    return result