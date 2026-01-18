import unittest
from src.library import Library


# ==========================
# Sprint 1 Tests
# ==========================
class TestLibrarySprint1(unittest.TestCase):

    def setUp(self):
        self.lib = Library()

    def test_add_book_success(self):
        self.lib.add_book("101", "Python", "Guido")
        self.assertIn("101", self.lib.books)

    def test_duplicate_book(self):
        self.lib.add_book("101", "Python", "Guido")
        with self.assertRaises(ValueError):
            self.lib.add_book("101", "C++", "Bjarne")


# ==========================
# Sprint 2 Tests
# ==========================
class TestLibrarySprint2(unittest.TestCase):

    def setUp(self):
        self.lib = Library()
        # ✅ VERY IMPORTANT
        self.lib.add_book("101", "Python", "Guido")

    def test_borrow_book(self):
        self.lib.borrow_book("101")
        self.assertTrue(self.lib.books["101"]["borrowed"])

    def test_borrow_unavailable(self):
        self.lib.borrow_book("101")
        with self.assertRaises(ValueError):
            self.lib.borrow_book("101")

    def test_return_book(self):
        self.lib.borrow_book("101")
        self.lib.return_book("101")
        self.assertFalse(self.lib.books["101"]["borrowed"])


# ==========================
# Sprint 3 Tests
# ==========================
class TestLibrarySprint3(unittest.TestCase):

    def setUp(self):
        self.lib = Library()
        self.lib.add_book("101", "Python", "Guido")

    def test_report_header(self):
        report = self.lib.generate_report()
        self.assertIn("BookID", report)

    def test_report_contains_book(self):
        report = self.lib.generate_report()
        self.assertIn("Python", report)


if __name__ == "__main__":
    unittest.main()

