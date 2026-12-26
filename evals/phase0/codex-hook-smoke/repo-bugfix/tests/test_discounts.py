import unittest

from src.discounts import discounted_price


class DiscountedPriceTests(unittest.TestCase):
    def test_ten_percent_discount_on_one_hundred(self):
        self.assertEqual(discounted_price(100, 10), 90.0)

    def test_twenty_five_percent_discount_on_eighty(self):
        self.assertEqual(discounted_price(80, 25), 60.0)

    def test_negative_percentage_is_rejected(self):
        with self.assertRaises(ValueError):
            discounted_price(100, -1)

    def test_percentage_over_one_hundred_is_rejected(self):
        with self.assertRaises(ValueError):
            discounted_price(100, 101)


if __name__ == "__main__":
    unittest.main()
