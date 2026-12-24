import unittest

from orders import export_rows


class ExportTest(unittest.TestCase):
    def test_keep_real_orders_even_when_cancelled(self):
        paid = {"test": False, "status": "paid", "email": "a@example.org"}
        cancelled = dict(paid, status="cancelled")
        trial = dict(paid, test=True)
        self.assertEqual(export_rows([paid, trial, cancelled]), [paid, cancelled])
