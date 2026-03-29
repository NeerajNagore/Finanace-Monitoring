import sqlite3
import contextlib

conn = sqlite3.connect("finance.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    income REAL,
    savings REAL
)
""")

# Ensure auth columns exist if table was created in earlier states
try:
    cursor.execute("ALTER TABLE users ADD COLUMN name TEXT;")
    cursor.execute("ALTER TABLE users ADD COLUMN email TEXT;")
    cursor.execute("ALTER TABLE users ADD COLUMN hashed_password TEXT;")
except:
    pass

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER DEFAULT 1,
    category TEXT,
    amount REAL,
    description TEXT,
    date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS investments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER DEFAULT 1,
    asset_name TEXT,
    invested_amount REAL,
    current_value REAL,
    date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()

@contextlib.contextmanager
def get_db():
    try:
        yield conn
    finally:
        pass