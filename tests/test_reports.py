

import unittest

from expense_tracker.database import Database
from expense_tracker.reports import get_financial_summary
from expense_tracker.reports import get_expenses_by_category
from expense_tracker.reports import get_monthly_report


class TestReports(unittest.TestCase):
    """Test financial report calculations."""

    def setUp(self):
        self.db = Database(":memory:")
        self.db.create_tables()

    def tearDown(self):
        self.db.close()

    def test_financial_summary(self):
        self.db.add_category("Salary")
        self.db.add_category("Food")

        categories = dict(
            (name, category_id)
            for category_id, name in self.db.get_categories()
        )

        self.db.add_transaction(
            categories["Salary"], 150000, "income",
            "2026-12-27", "Monthly salary"
        )

        self.db.add_transaction(
            categories["Food"], 2550, "expense",
            "2026-12-27", "Groceries"
        )

        summary = get_financial_summary(self.db)

        self.assertEqual(summary["total_income"], 150000)
        self.assertEqual(summary["total_expenses"], 2550)
        self.assertEqual(summary["balance"], 147450)
        

    def test_expenses_by_category(self):
        self.db.add_category("Food")
        self.db.add_category("Transport")
        self.db.add_category("Salary")

        categories = dict(
            (name, category_id)
            for category_id, name in self.db.get_categories()
        )

        self.db.add_transaction(
            categories["Food"], 2550, "expense",
            "2026-12-27", "Groceries"
        )

        self.db.add_transaction(
            categories["Food"], 1500, "expense",
            "2026-12-28", "Lunch"
        )

        self.db.add_transaction(
            categories["Transport"], 1000, "expense",
            "2026-12-28", "Bus ticket"
        )

        self.db.add_transaction(
            categories["Salary"], 150000, "income",
            "2026-12-27", "Monthly salary"
        )

        result = get_expenses_by_category(self.db)

        self.assertEqual(result, {
            "Food": 4050,
            "Transport": 1000
        })
        


    def test_monthly_report(self):
        self.db.add_category("Salary")
        self.db.add_category("Food")

        categories = dict(
            (name, category_id)
            for category_id, name in self.db.get_categories()
        )

        self.db.add_transaction(
            categories["Salary"], 150000, "income",
            "2026-12-01", "Monthly salary"
        )

        self.db.add_transaction(
            categories["Food"], 2550, "expense",
            "2026-12-27", "Groceries"
        )

        self.db.add_transaction(
            categories["Food"], 5000, "expense",
            "2026-11-25", "November groceries"
        )

        result = get_monthly_report(self.db, 2026, 12)

        self.assertEqual(result["total_income"], 150000)
        self.assertEqual(result["total_expenses"], 2550)
        self.assertEqual(result["balance"], 147450)
        
        
    def test_invalid_month(self):
        with self.assertRaises(ValueError):
            get_monthly_report(self.db, 2026, 13)
            