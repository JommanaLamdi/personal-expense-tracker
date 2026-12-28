# -*- coding: utf-8 -*-

import sqlite3
from decimal import Decimal, InvalidOperation
from expense_tracker.reports import get_financial_summary
from expense_tracker.reports import get_expenses_by_category
from expense_tracker.reports import get_monthly_report
from expense_tracker.export import export_transactions
from expense_tracker.config import CURRENCY, DEFAULT_EXPORT_PATH


def show_menu():
    """Display the main menu of the expense tracker."""
    print("\n" + "=" * 40)
    print("       PERSONAL EXPENSE TRACKER")
    print("=" * 40)
    print("1. Add category")
    print("2. View categories")
    print("3. Update category")
    print("4. Add transaction")
    print("5. View transactions")
    print("6. Update transaction")
    print("7. Financial summary")
    print("8. Expenses by category")
    print("9. Monthly report")
    print("10. Export to CSV")
    print("0. Exit")
    print("=" * 40)



def run_menu(db):
    """Run the interactive command-line menu."""
    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "0":
                print("Goodbye!")
                break

            elif choice == "1":
                add_category_menu(db)

            elif choice == "2":
                view_categories_menu(db)

            elif choice == "3":
                update_category_menu(db)

            
            elif choice == "4":
                add_transaction_menu(db)

            
            elif choice == "5":
                view_transactions_menu(db)

            elif choice == "6":
                update_transaction_menu(db)

            elif choice == "7":
                financial_summary_menu(db)

            elif choice == "8":
                expenses_by_category_menu(db)

            elif choice == "9":
                monthly_report_menu(db)

            elif choice == "10":
                export_transactions_menu(db)



            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:
            print(f"Invalid input: {error}")

        except sqlite3.IntegrityError as error:
            print(f"Database error: {error}")
            
        except OSError as error:
            print(f"File error: {error}")




def add_category_menu(db):
    """Ask the user for a category name and save it."""
    name = input("Enter category name: ").strip()
    db.add_category(name)
    print("Category added successfully.")


def view_categories_menu(db):
    """Display all available categories."""
    categories = db.get_categories()

    if not categories:
        print("No categories found.")
        return

    print("\nCategories:")
    for category_id, name in categories:
        print(f"{category_id}. {name}")


def update_category_menu(db):
    """Ask the user which category to update."""
    view_categories_menu(db)

    category_id = int(input("Enter category ID: "))
    new_name = input("Enter new category name: ").strip()

    if db.update_category(category_id, new_name):
        print("Category updated successfully.")
    else:
        print("Category not found.")
        


def parse_amount(amount_text):
    """Convert a positive amount to integer cents."""
    try:
        amount = Decimal(amount_text.strip())
    except InvalidOperation:
        raise ValueError("Amount must be a valid number.")

    if not amount.is_finite() or amount <= 0:
        raise ValueError("Amount must be positive and finite.")

    cents = amount * 100

    if cents != cents.to_integral_value():
        raise ValueError("Amount cannot have more than two decimal places.")

    return int(cents)



def add_transaction_menu(db):
    """Ask the user for transaction details and save them."""
    if not db.get_categories():
        print("Please add a category first.")
        return

    view_categories_menu(db)

    category_id = int(input("Enter category ID: "))
    amount_cents = parse_amount(input(f"Enter amount ({CURRENCY}): "))
    transaction_type = input("Enter type (income/expense): ").strip().lower()
    date = input("Enter date (YYYY-MM-DD): ").strip()
    description = input("Enter description (optional): ").strip()

    db.add_transaction(
        category_id,
        amount_cents,
        transaction_type,
        date,
        description
    )

    print("Transaction added successfully.")



def view_transactions_menu(db):
    """Display all financial transactions."""
    transactions = db.get_transactions()

    if not transactions:
        print("No transactions found.")
        return

    print("\nTransactions:")

    for transaction in transactions:
        transaction_id, category, amount_cents, transaction_type, date, description = transaction

        amount = Decimal(amount_cents) / 100

        print(
            f"ID: {transaction_id} | "
            f"Category: {category} | "
            f"Amount: {amount:.2f} {CURRENCY} | "
            f"Type: {transaction_type} | "
            f"Date: {date} | "
            f"Description: {description or '-'}"
        )


def update_transaction_menu(db):
    """Ask the user which transaction to update."""
    if not db.get_transactions():
        print("No transactions found.")
        return

    view_transactions_menu(db)

    transaction_id = int(input("Enter transaction ID: "))

    view_categories_menu(db)

    category_id = int(input("Enter new category ID: "))
    amount_cents = parse_amount(input(f"Enter new amount ({CURRENCY}): "))
    transaction_type = input("Enter new type (income/expense): ").strip().lower()
    date = input("Enter new date (YYYY-MM-DD): ").strip()
    description = input("Enter new description (optional): ").strip()

    if db.update_transaction(
        transaction_id,
        category_id,
        amount_cents,
        transaction_type,
        date,
        description
    ):
        print("Transaction updated successfully.")
    else:
        print("Transaction not found.")
        

def financial_summary_menu(db):
    """Display the overall financial summary."""
    summary = get_financial_summary(db)

    income = Decimal(summary["total_income"]) / 100
    expenses = Decimal(summary["total_expenses"]) / 100
    balance = Decimal(summary["balance"]) / 100

    print("\nFinancial Summary:")
    print(f"Total income: {income:.2f} {CURRENCY}")
    print(f"Total expenses: {expenses:.2f} {CURRENCY}")
    print(f"Balance: {balance:.2f} {CURRENCY}")
    

def expenses_by_category_menu(db):
    """Display total expenses for each category."""
    expenses = get_expenses_by_category(db)

    if not expenses:
        print("No expenses found.")
        return

    print("\nExpenses by Category:")

    for category, amount_cents in sorted(expenses.items()):
        amount = Decimal(amount_cents) / 100
        print(f"{category}: {amount:.2f} {CURRENCY}")

        
def monthly_report_menu(db):
    """Display the financial report for a selected month."""
    year = int(input("Enter year (YYYY): "))
    month = int(input("Enter month (1-12): "))

    report = get_monthly_report(db, year, month)

    income = Decimal(report["total_income"]) / 100
    expenses = Decimal(report["total_expenses"]) / 100
    balance = Decimal(report["balance"]) / 100

    print(f"\nMonthly Report ({year:04d}-{month:02d}):")
    print(f"Total income: {income:.2f} {CURRENCY}")
    print(f"Total expenses: {expenses:.2f} {CURRENCY}")
    print(f"Balance: {balance:.2f} {CURRENCY}")
    

def export_transactions_menu(db):
    """Export financial transactions to a CSV file."""
    file_path = input(f"Enter CSV file path [{DEFAULT_EXPORT_PATH}]: ").strip()

    if not file_path:
      file_path = DEFAULT_EXPORT_PATH

    count = export_transactions(db, file_path)

    print(f"{count} transaction(s) exported successfully.")
    print(f"File saved to: {file_path}")
    