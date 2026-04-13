import unittest
from sort import sort


class TestSort(unittest.TestCase):

    # STANDARD: not bulky and not heavy
    def test_standard_small_light(self):
        self.assertEqual(sort(10, 10, 10, 5), "STANDARD")

    def test_standard_just_under_volume_threshold(self):
        self.assertEqual(sort(99, 99, 99), "STANDARD") if False else \
            self.assertEqual(sort(100, 100, 99, 19), "STANDARD")

    def test_standard_just_under_all_thresholds(self):
        self.assertEqual(sort(149, 149, 44, 19), "STANDARD")

    # SPECIAL: bulky only (volume >= 1,000,000)
    def test_special_bulky_by_volume(self):
        self.assertEqual(sort(100, 100, 100, 10), "SPECIAL")

    def test_special_bulky_exact_volume_threshold(self):
        self.assertEqual(sort(100, 100, 100, 0), "SPECIAL")

    # SPECIAL: bulky only (single dimension >= 150)
    def test_special_bulky_by_width(self):
        self.assertEqual(sort(150, 1, 1, 1), "SPECIAL")

    def test_special_bulky_by_height(self):
        self.assertEqual(sort(1, 150, 1, 1), "SPECIAL")

    def test_special_bulky_by_length(self):
        self.assertEqual(sort(1, 1, 150, 1), "SPECIAL")

    # SPECIAL: heavy only
    def test_special_heavy(self):
        self.assertEqual(sort(10, 10, 10, 20), "SPECIAL")

    def test_special_heavy_above_threshold(self):
        self.assertEqual(sort(10, 10, 10, 50), "SPECIAL")

    # REJECTED: both bulky and heavy
    def test_rejected_bulky_volume_and_heavy(self):
        self.assertEqual(sort(200, 200, 200, 30), "REJECTED")

    def test_rejected_bulky_dimension_and_heavy(self):
        self.assertEqual(sort(150, 1, 1, 20), "REJECTED")

    def test_rejected_exact_thresholds(self):
        self.assertEqual(sort(100, 100, 100, 20), "REJECTED")

    # Edge cases
    def test_zero_dimensions(self):
        self.assertEqual(sort(0, 0, 0, 0), "STANDARD")

    def test_large_single_dimension_and_heavy(self):
        self.assertEqual(sort(1, 1, 1_000_000, 25), "REJECTED")

    def test_mass_exactly_at_threshold(self):
        self.assertEqual(sort(10, 10, 10, 20), "SPECIAL")

    def test_dimension_exactly_at_threshold(self):
        self.assertEqual(sort(150, 10, 10, 10), "SPECIAL")


if __name__ == "__main__":
    unittest.main()
