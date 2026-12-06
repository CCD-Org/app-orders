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


if __name__ == "__main__":
    unittest.main()
