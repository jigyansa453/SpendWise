
import sqlite3
from pathlib import Path

# Get the location of the current file
BASE_DIR = Path(__file__).resolve().parent

# Database file location
DB_PATH = BASE_DIR / "expenses.db"


# Function to connect to the database
def get_connection():

    conn = sqlite3.connect(DB_PATH)

    # Allows us to access columns using their names
    conn.row_factory = sqlite3.Row

    # Enable foreign key support
    conn.execute("PRAGMA foreign_keys = ON")

    return conn


# Function to create database tables
def init_db():

    conn = get_connection()

    cursor = conn.cursor()

    # TABLE 1: USERS
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (

            user_id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            age_group TEXT,

            occupation TEXT NOT NULL,

            monthly_income REAL NOT NULL DEFAULT 0,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
    """)

    # TABLE 2: RECURRING EXPENSES
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS recurring_expenses (

            expense_id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER NOT NULL,

            expense_name TEXT NOT NULL,

            amount REAL NOT NULL,

            category TEXT,

            due_date INTEGER,

            FOREIGN KEY (user_id)
            REFERENCES users(user_id)
            ON DELETE CASCADE

        )
    """)

    # TABLE 3: TRANSACTIONS
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (

            transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER NOT NULL,

            title TEXT NOT NULL,

            amount REAL NOT NULL,

            category TEXT NOT NULL,

            date TEXT NOT NULL,

            payment_method TEXT,

            notes TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (user_id)
            REFERENCES users(user_id)
            ON DELETE CASCADE

        )
    """)

    # Save changes
    conn.commit()

    # Close database connection
    conn.close()

    print("Database created successfully!")
    print("All tables are ready.")


# Run database initialization
if __name__ == "__main__":

    init_db()


# ==========================================
# USER OPERATIONS
# ==========================================

# CREATE: Add a new user
def add_user(name, age_group, occupation, monthly_income):

    if not name.strip():
        raise ValueError("Name cannot be empty.")

    if occupation not in ("Student", "Working"):
        raise ValueError("Invalid occupation.")

    if monthly_income < 0:
        raise ValueError("Income cannot be negative.")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO users
        (name, age_group, occupation, monthly_income)
        VALUES (?, ?, ?, ?)
    """, (name.strip(), age_group, occupation, monthly_income))

    user_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return user_id


# READ: Get user information
def get_user(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM users
        WHERE user_id = ?
    """, (user_id,))

    user = cursor.fetchone()

    conn.close()

    return user


# UPDATE: Change monthly income
def update_income(user_id, new_income):

    if new_income < 0:
        raise ValueError("Income cannot be negative.")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE users
        SET monthly_income = ?
        WHERE user_id = ?
    """, (new_income, user_id))

    updated = cursor.rowcount > 0

    conn.commit()
    conn.close()

    return updated


# ==========================================
# RECURRING EXPENSE OPERATIONS
# ==========================================

# CREATE: Add recurring expense
def add_recurring_expense(
    user_id, expense_name, amount, category, due_date
):

    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    if not 1 <= due_date <= 31:
        raise ValueError("Due date must be between 1 and 31.")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO recurring_expenses
        (user_id, expense_name, amount, category, due_date)
        VALUES (?, ?, ?, ?, ?)
    """, (user_id, expense_name, amount, category, due_date))

    expense_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return expense_id


# READ: Get recurring expenses
def get_recurring_expenses(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM recurring_expenses
        WHERE user_id = ?
        ORDER BY due_date
    """, (user_id,))

    expenses = cursor.fetchall()

    conn.close()

    return expenses


# ==========================================
# TRANSACTION OPERATIONS
# ==========================================

# CREATE: Add a new transaction
def add_transaction(
    user_id, title, amount, category,
    date, payment_method, notes=""
):

    if not title.strip():
        raise ValueError("Expense title cannot be empty.")

    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO transactions
        (
            user_id, title, amount, category,
            date, payment_method, notes
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        user_id, title.strip(), amount, category,
        date, payment_method, notes
    ))

    transaction_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return transaction_id


# READ: Get all transactions of a user
def get_transactions(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM transactions
        WHERE user_id = ?
        ORDER BY date DESC, transaction_id DESC
    """, (user_id,))

    transactions = cursor.fetchall()

    conn.close()

    return transactions


# UPDATE: Edit an existing transaction
def update_transaction(
    transaction_id, user_id, title, amount,
    category, date, payment_method, notes=""
):

    if not title.strip():
        raise ValueError("Expense title cannot be empty.")

    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE transactions
        SET title = ?,
            amount = ?,
            category = ?,
            date = ?,
            payment_method = ?,
            notes = ?
        WHERE transaction_id = ? AND user_id = ?
    """, (
        title.strip(), amount, category,
        date, payment_method, notes,
        transaction_id, user_id
    ))

    updated = cursor.rowcount > 0

    conn.commit()
    conn.close()

    return updated


# DELETE: Remove a transaction
def delete_transaction(transaction_id, user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM transactions
        WHERE transaction_id = ? AND user_id = ?
    """, (transaction_id, user_id))

    deleted = cursor.rowcount > 0

    conn.commit()
    conn.close()

    return deleted
