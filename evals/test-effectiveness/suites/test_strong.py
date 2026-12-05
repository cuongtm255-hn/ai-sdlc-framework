"""Bộ test mẫu TỐT: kiểm tra biên, giá trị chính xác và trường hợp lỗi."""
import unittest

from pricing import compute_total


class TestComputeTotal(unittest.TestCase):
    def test_basic_with_shipping(self):
        self.assertEqual(compute_total([(10.0, 2)]), 35.0)  # 20 + ship 15

    def test_quantity_multiplies(self):
        self.assertEqual(compute_total([(30.0, 3), (5.0, 1)]), 110.0)  # 95 + 15

    def test_coupon_at_threshold(self):
        self.assertEqual(compute_total([(100.0, 1)], coupon="SAVE10"), 105.0)  # 90 + 15

    def test_coupon_below_threshold_ignored(self):
        self.assertEqual(compute_total([(99.0, 1)], coupon="SAVE10"), 114.0)

    def test_unknown_coupon_ignored(self):
        self.assertEqual(compute_total([(150.0, 1)], coupon="FAKE"), 165.0)

    def test_vip_discount(self):
        self.assertEqual(compute_total([(100.0, 1)], vip=True), 110.0)  # 95 + 15

    def test_coupon_then_vip(self):
        self.assertEqual(compute_total([(300.0, 1)], coupon="SAVE10", vip=True), 256.5)

    def test_free_shipping_at_threshold(self):
        self.assertEqual(compute_total([(200.0, 1)]), 200.0)

    def test_free_shipping_uses_discounted_amount(self):
        # subtotal 210 >= 200 nhưng sau SAVE10 còn 189 -> phải tính ship
        self.assertEqual(compute_total([(210.0, 1)], coupon="SAVE10"), 204.0)

    def test_rounding(self):
        self.assertEqual(compute_total([(0.1, 3)]), 15.3)  # 0.30000000000000004 + 15 -> 15.3

    def test_zero_qty_rejected(self):
        with self.assertRaises(ValueError):
            compute_total([(10.0, 0)])

    def test_negative_price_rejected(self):
        with self.assertRaises(ValueError):
            compute_total([(-1.0, 1)])

    def test_non_integer_qty_rejected(self):
        with self.assertRaises(ValueError):
            compute_total([(10.0, 1.5)])


if __name__ == "__main__":
    unittest.main()
