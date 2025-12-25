import sqlite3

def get_connection():
    return sqlite3.connect("database.db")

def create_tables():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS images (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        path TEXT,
        label TEXT
    )
    """)

    conn.commit()
    conn.close()
