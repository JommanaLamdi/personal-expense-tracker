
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