"""Bộ test mẫu YẾU — kiểu test AI hay sinh ra để "cho qua":
chạy code nhưng khẳng định quá lỏng, không kiểm tra biên hay lỗi.
Tất cả đều PASS trên code đúng nhưng bỏ sót phần lớn lỗi cài vào."""
import unittest

from pricing import compute_total


class TestComputeTotal(unittest.TestCase):
    def test_returns_number(self):
        self.assertIsInstance(compute_total([(10.0, 2)]), float)

    def test_total_positive(self):
        self.assertGreater(compute_total([(50.0, 1)]), 0)

    def test_coupon_runs(self):
        result = compute_total([(120.0, 1)], coupon="SAVE10")
        self.assertIsNotNone(result)

    def test_vip_runs(self):
        self.assertTrue(compute_total([(80.0, 1)], vip=True) > 0)


if __name__ == "__main__":
    unittest.main()
