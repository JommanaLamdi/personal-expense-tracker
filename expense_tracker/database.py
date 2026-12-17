
import sqlite3
from datetime import datetime

class Database:
    """Manage the expense tracker database."""

    def __init__(self, db_path):
        self.connection = sqlite3.connect(db_path)
        self.connection.execute("PRAGMA foreign_keys = ON")

    def create_tables(self):
        """Create the database tables."""

        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL UNIQUE
            )
        """)

        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY,
                category_id INTEGER NOT NULL,
                amount_cents INTEGER NOT NULL,
                type TEXT NOT NULL,
                date TEXT NOT NULL,
                description TEXT,
                FOREIGN KEY (category_id)
                    REFERENCES categories(id)
            )
        """)

        self.connection.commit()

    def close(self):
        """Close the database connection."""
        self.connection.close()

    def add_category(self, name):
        """Add a new category to the database."""

        name = name.strip()

        if not name:
            raise ValueError("Category name cannot be empty.")

        cursor = self.connection.execute(
            "INSERT INTO categories (name) VALUES (?)",
            (name,)
        )

        self.connection.commit()

        return cursor.lastrowid
    
    def get_categories(self):
       """Retrieve all categories from the database."""

       cursor = self.connection.execute(
           "SELECT id, name FROM categories ORDER BY name"
       )

       return cursor.fetchall()
   
    def update_category(self, category_id, new_name):
        """Update an existing category."""

        new_name = new_name.strip()

        if not new_name:
            raise ValueError("Category name cannot be empty.")

        cursor = self.connection.execute(
            "UPDATE categories SET name = ? WHERE id = ?",
            (new_name, category_id)
        )

        self.connection.commit()

        return cursor.rowcount > 0
    def add_transaction(self, category_id, amount_cents,
                        transaction_type, date, description=""):
        """Add a new financial transaction."""

        if type(amount_cents) is not int or amount_cents <= 0:
            raise ValueError("Amount must be a positive integer.")

        if transaction_type not in ("income", "expense"):
            raise ValueError("Type must be income or expense.")
        self.validate_date(date)

        cursor = self.connection.execute(
            """
            INSERT INTO transactions
            (category_id, amount_cents, type, date, description)
            VALUES (?, ?, ?, ?, ?)
            """,
            (category_id, amount_cents,
             transaction_type, date, description)
        )

        self.connection.commit()

        return cursor.lastrowid
    
    def get_transactions(self):
        """Retrieve all financial transactions."""

        cursor = self.connection.execute(
            """
            SELECT transactions.id,
                   categories.name,
                   transactions.amount_cents,
                   transactions.type,
                   transactions.date,
                   transactions.description
            FROM transactions
            JOIN categories
                ON transactions.category_id = categories.id
            ORDER BY transactions.date DESC,
                     transactions.id DESC
            """
        )

        return cursor.fetchall()
    
    def update_transaction(self, transaction_id, category_id,
                           amount_cents, transaction_type,
                           date, description=""):
        """Update an existing financial transaction."""

        if type(amount_cents) is not int or amount_cents <= 0:
            raise ValueError("Amount must be a positive integer.")

        if transaction_type not in ("income", "expense"):
            raise ValueError("Type must be income or expense.")
        self.validate_date(date)

        cursor = self.connection.execute(
            """
            UPDATE transactions
            SET category_id = ?,
                amount_cents = ?,
                type = ?,
                date = ?,
                description = ?
            WHERE id = ?
            """,
            (category_id, amount_cents, transaction_type,
             date, description, transaction_id)
        )

        self.connection.commit()

        return cursor.rowcount > 0
    
    def validate_date(self, date):
        """Validate the transaction date."""

        try:
            parsed_date = datetime.strptime(date, "%Y-%m-%d")
        except (ValueError, TypeError):
            raise ValueError("Date must be in YYYY-MM-DD format.")

        if parsed_date.strftime("%Y-%m-%d") != date:
            raise ValueError("Date must be in YYYY-MM-DD format.")