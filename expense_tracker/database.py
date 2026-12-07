
import sqlite3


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
