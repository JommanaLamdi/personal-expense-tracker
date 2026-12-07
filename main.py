
# Personal Expense Tracker
# Main program

from expense_tracker.database import Database


def main():
    print("Welcome to Personal Expense Tracker!")
    print("Manage your income and expenses easily.")

    db = Database("expenses.db")
    db.create_tables()

    print("Database initialized successfully!")

    db.close()


if __name__ == "__main__":
    main()
