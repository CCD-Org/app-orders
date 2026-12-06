import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import app  # noqa: E402


class AppTest(unittest.TestCase):
    def test_version(self):
        self.assertRegex(app.version(), r"^\d+\.\d+$")

    def test_get_order(self):
        o = app.get_order("ORD-1002")
        self.assertEqual((o["id"], o["customer"], o["total"]), ("ORD-1002", "C-2", 136.5))

    def test_get_order_unknown(self):
        with self.assertRaises(KeyError):
            app.get_order("ORD-0")


    def test_reorder_creates_new_order(self):
        o = app.reorder("ORD-1001")
        self.assertNotEqual(o["id"], "ORD-1001")
        self.assertEqual((o["status"], o["reorderOf"], o["total"]), ("new", "ORD-1001", 98.0))
        self.assertEqual(app.get_order(o["id"])["customer"], "C-1")


    def test_mark_invoiced(self):
        o = app.mark_invoiced("ORD-1002", "FV/1002")
        self.assertEqual((o["status"], o["invoice"]), ("invoiced", "FV/1002"))


if __name__ == "__main__":
    unittest.main()
