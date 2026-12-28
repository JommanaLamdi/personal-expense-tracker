import csv
from decimal import Decimal
from expense_tracker.config import CURRENCY


def export_transactions(db, file_path):
    """Export all financial transactions to a CSV file."""

    transactions = db.get_transactions()

    with open(file_path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)

        writer.writerow([
            "ID",
            "Category",
            f"Amount ({CURRENCY})",
            "Type",
            "Date",
            "Description"
        ])

        for transaction in transactions:
            transaction_id, category, amount_cents, transaction_type, date, description = transaction

            writer.writerow([
                transaction_id,
                category,
                f"{Decimal(amount_cents) / 100:.2f}",
                transaction_type,
                date,
                description
            ])

    return len(transactions)