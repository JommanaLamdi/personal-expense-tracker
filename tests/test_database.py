
import unittest

from expense_tracker.database import Database


class TestDatabase(unittest.TestCase):
    """Test database operations."""

    def setUp(self):
        self.db = Database(":memory:")
        self.db.create_tables()

    def tearDown(self):
        self.db.close()

    def test_add_category(self):
        self.db.add_category("Food")
        categories = self.db.get_categories()

        self.assertEqual(len(categories), 1)
        self.assertEqual(categories[0][1], "Food")
        

    def test_empty_category(self):
        with self.assertRaises(ValueError):
            self.db.add_category("")
            


    def test_add_transaction(self):
        self.db.add_category("Food")
        category_id = self.db.get_categories()[0][0]

        self.db.add_transaction(
            category_id, 2550, "expense",
            "2026-12-27", "Groceries"
        )

        transactions = self.db.get_transactions()

        self.assertEqual(len(transactions), 1)
        self.assertEqual(transactions[0][1], "Food")
        self.assertEqual(transactions[0][2], 2550)
        self.assertEqual(transactions[0][3], "expense")
        self.assertEqual(transactions[0][4], "2026-12-27")
        self.assertEqual(transactions[0][5], "Groceries")
        

    def test_invalid_transaction_amount(self):
        self.db.add_category("Food")
        category_id = self.db.get_categories()[0][0]

        with self.assertRaises(ValueError):
            self.db.add_transaction(
                category_id, -2550, "expense",
                "2026-12-27", "Groceries"
            )
            
    
            
    def test_invalid_transaction_date(self):
        self.db.add_category("Food")
        category_id = self.db.get_categories()[0][0]

        with self.assertRaises(ValueError):
            self.db.add_transaction(
                category_id, 2550, "expense",
                "2026-02-30", "Groceries"
            )
            
            

    def test_update_category(self):
        self.db.add_category("Food")
        category_id = self.db.get_categories()[0][0]

        self.db.update_category(category_id, "Groceries")

        categories = self.db.get_categories()

        self.assertEqual(len(categories), 1)
        self.assertEqual(categories[0][0], category_id)
        self.assertEqual(categories[0][1], "Groceries")
        
        

    def test_update_transaction(self):
        self.db.add_category("Food")
        category_id = self.db.get_categories()[0][0]

        self.db.add_transaction(
            category_id, 2550, "expense",
            "2026-12-27", "Groceries"
        )

        transaction_id = self.db.get_transactions()[0][0]

        self.db.update_transaction(
            transaction_id, category_id, 4550, "expense",
            "2026-12-28", "Updated groceries"
        )

        transactions = self.db.get_transactions()

        self.assertEqual(len(transactions), 1)
        self.assertEqual(transactions[0][0], transaction_id)
        self.assertEqual(transactions[0][1], "Food")
        self.assertEqual(transactions[0][2], 4550)
        self.assertEqual(transactions[0][3], "expense")
        self.assertEqual(transactions[0][4], "2026-12-28")
        self.assertEqual(transactions[0][5], "Updated groceries")