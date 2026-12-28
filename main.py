# Personal Expense Tracker
# Main program

from expense_tracker.database import Database
from expense_tracker.cli import run_menu
from expense_tracker.config import DATABASE_PATH


def main():
    print("Welcome to Personal Expense Tracker!")
    print("Manage your income and expenses easily.")

    db = Database(DATABASE_PATH)

    try:
        db.create_tables()

        print("Database initialized successfully!")

        run_menu(db)

    finally:
        db.close()


if __name__ == "__main__":
    main()
    