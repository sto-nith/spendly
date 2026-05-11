import sqlite3
from werkzeug.security import generate_password_hash


def get_db():
    """
    Returns a SQLite connection with row_factory and foreign keys enabled.
    """
    conn = sqlite3.connect('expense_tracker.db')
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON')
    return conn


def init_db():
    """
    Creates all tables using CREATE TABLE IF NOT EXISTS.
    Safe to call multiple times.
    """
    conn = get_db()
    cursor = conn.cursor()

    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT DEFAULT (datetime('now'))
        )
    ''')

    # Create expenses table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            description TEXT,
            created_at TEXT DEFAULT (datetime('now')),
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')

    conn.commit()
    conn.close()


def seed_db():
    """
    Inserts sample data for development.
    Checks if data already exists to prevent duplicates.
    """
    conn = get_db()
    cursor = conn.cursor()

    # Check if users table already has data
    cursor.execute('SELECT COUNT(*) FROM users')
    if cursor.fetchone()[0] > 0:
        conn.close()
        return

    # Insert demo user
    password_hash = generate_password_hash('demo123')
    cursor.execute(
        'INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)',
        ('Demo User', 'demo@spendly.com', password_hash)
    )

    user_id = cursor.lastrowid

    # Insert 8 sample expenses covering all categories
    expenses = [
        (user_id, 450.00, 'Food', '2026-05-03', 'Grocery shopping at local market'),
        (user_id, 280.00, 'Food', '2026-05-08', 'Dinner at restaurant'),
        (user_id, 150.00, 'Transport', '2026-05-05', 'Metro card recharge'),
        (user_id, 2500.00, 'Bills', '2026-05-01', 'Electricity bill payment'),
        (user_id, 800.00, 'Health', '2026-05-06', 'Medical checkup and medicines'),
        (user_id, 500.00, 'Entertainment', '2026-05-09', 'Movie tickets and snacks'),
        (user_id, 1200.00, 'Shopping', '2026-05-04', 'New running shoes'),
        (user_id, 350.00, 'Other', '2026-05-07', 'Gift for friend'),
    ]

    cursor.executemany(
        'INSERT INTO expenses (user_id, amount, category, date, description) VALUES (?, ?, ?, ?, ?)',
        expenses
    )

    conn.commit()
    conn.close()
