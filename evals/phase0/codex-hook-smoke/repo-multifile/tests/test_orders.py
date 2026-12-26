import unittest

from src.orders import order_total


class OrderTotalTests(unittest.TestCase):
    def test_order_total(self):
        self.assertEqual(order_total([12.50, 7.50]), 20.0)

    def test_empty_order_total(self):
        self.assertEqual(order_total([]), 0.0)


if __name__ == "__main__":
    unittest.main()
