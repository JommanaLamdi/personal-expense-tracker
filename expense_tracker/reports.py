# -*- coding: utf-8 -*-


def get_financial_summary(db):
    """Calculate total income, expenses and balance in cents."""
    transactions = db.get_transactions()

    total_income = sum(
        transaction[2]
        for transaction in transactions
        if transaction[3] == "income"
    )

    total_expenses = sum(
        transaction[2]
        for transaction in transactions
        if transaction[3] == "expense"
    )

    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "balance": total_income - total_expenses
    }



def get_expenses_by_category(db):
    """Calculate total expenses per category in cents."""
    expenses = {}

    for transaction in db.get_transactions():
        category = transaction[1]
        amount = transaction[2]
        transaction_type = transaction[3]

        if transaction_type == "expense":
            expenses[category] = expenses.get(category, 0) + amount

    return expenses



def get_monthly_report(db, year, month):
    """Calculate income, expenses and balance for a selected month."""
    
    if type(year) is not int or not 1 <= year <= 9999:
        raise ValueError("Year must be an integer between 1 and 9999.")

    if type(month) is not int or not 1 <= month <= 12:
        raise ValueError("Month must be an integer between 1 and 12.")


    period = f"{year:04d}-{month:02d}"

    transactions = [
        transaction
        for transaction in db.get_transactions()
        if transaction[4].startswith(period + "-")
    ]

    total_income = sum(
        transaction[2]
        for transaction in transactions
        if transaction[3] == "income"
    )

    total_expenses = sum(
        transaction[2]
        for transaction in transactions
        if transaction[3] == "expense"
    )

    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "balance": total_income - total_expenses
    }
