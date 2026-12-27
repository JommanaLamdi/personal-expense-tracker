

import unittest
import csv
from pathlib import Path
from tempfile import TemporaryDirectory

from expense_tracker.database import Database
from expense_tracker.export import export_transactions


class TestExport(unittest.TestCase):
    """Test CSV export functionality."""

    def setUp(self):
        self.db = Database(":memory:")
        self.db.create_tables()

    def tearDown(self):
        self.db.close()

    def test_export_transactions(self):
        self.db.add_category("Food")
        category_id = self.db.get_categories()[0][0]

        self.db.add_transaction(
            category_id, 2550, "expense",
            "2026-12-27", "Groceries"
        )

        with TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "transactions.csv"

            count = export_transactions(self.db, file_path)

            self.assertEqual(count, 1)
            self.assertTrue(file_path.exists())

            with open(file_path, encoding="utf-8-sig", newline="") as file:
                rows = list(csv.reader(file))

            self.assertEqual(len(rows), 2)
            self.assertEqual(rows[1][1], "Food")
            self.assertEqual(rows[1][2], "25.50")
            self.assertEqual(rows[1][3], "expense")
            self.assertEqual(rows[1][4], "2026-12-27")
            self.assertEqual(rows[1][5], "Groceries")