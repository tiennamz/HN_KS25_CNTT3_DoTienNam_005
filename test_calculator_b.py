import unittest
from calculator import compute_sum, compute_max, compute_min, compute_average


class TestComputeSum(unittest.TestCase):
    """Test cases cho hàm compute_sum"""

    # ===== Hợp lệ =====
    def test_sum_integers(self):
        self.assertEqual(compute_sum([1, 2, 3, 4]), 10)

    def test_sum_floats(self):
        self.assertAlmostEqual(compute_sum([1.5, 2.5, 3.0]), 7.0)

    def test_sum_mixed(self):
        self.assertAlmostEqual(compute_sum([1, 2.5, 3]), 6.5)

    def test_sum_empty_list(self):
        self.assertEqual(compute_sum([]), 0)

    def test_sum_large_numbers(self):
        self.assertEqual(compute_sum([1000000, 2000000]), 3000000)

    # ===== Không hợp lệ =====
    def test_sum_invalid_type(self):
        with self.assertRaises(TypeError):
            compute_sum("123")

    def test_sum_with_string_in_list(self):
        with self.assertRaises(TypeError):
            compute_sum([1, "2", 3])


class TestComputeMax(unittest.TestCase):
    """Test cases cho hàm compute_max"""

    # ===== Hợp lệ =====
    def test_max_integers(self):
        self.assertEqual(compute_max([1, 5, 3]), 5)

    def test_max_floats(self):
        self.assertEqual(compute_max([1.5, 2.5, 0.5]), 2.5)

    def test_max_mixed(self):
        self.assertEqual(compute_max([1, 2.5, 3]), 3)

    def test_max_empty_list(self):
        self.assertIsNone(compute_max([]))

    def test_max_negative_numbers(self):
        self.assertEqual(compute_max([-10, -20, -5]), -5)

    # ===== Không hợp lệ =====
    def test_max_invalid_type(self):
        with self.assertRaises(TypeError):
            compute_max("abc")

    def test_max_with_string_in_list(self):
        with self.assertRaises(TypeError):
            compute_max([1, "2", 3])


class TestComputeMin(unittest.TestCase):
    """Test cases cho hàm compute_min"""

    # ===== Hợp lệ =====
    def test_min_integers(self):
        self.assertEqual(compute_min([1, 5, 3]), 1)

    def test_min_floats(self):
        self.assertEqual(compute_min([1.5, 2.5, 0.5]), 0.5)

    def test_min_mixed(self):
        self.assertEqual(compute_min([1, 2.5, -3]), -3)

    def test_min_empty_list(self):
        self.assertIsNone(compute_min([]))

    def test_min_negative_numbers(self):
        self.assertEqual(compute_min([-10, -20, -5]), -20)

    # ===== Không hợp lệ =====
    def test_min_invalid_type(self):
        with self.assertRaises(TypeError):
            compute_min(123)

    def test_min_with_string_in_list(self):
        with self.assertRaises(TypeError):
            compute_min([1, "2", 3])


class TestComputeAverage(unittest.TestCase):
    """Test cases cho hàm compute_average"""

    # ===== Hợp lệ =====
    def test_average_integers(self):
        self.assertEqual(compute_average([10, 20, 30]), 20.0)

    def test_average_floats(self):
        self.assertAlmostEqual(compute_average([1.5, 2.5, 3.5]), 2.5)

    def test_average_mixed(self):
        self.assertAlmostEqual(compute_average([1, 2.5, 3]), 2.1666, places=3)

    def test_average_empty_list(self):
        self.assertEqual(compute_average([]), 0)

    def test_average_single_element(self):
        self.assertEqual(compute_average([42]), 42.0)

    def test_average_negative_numbers(self):
        self.assertEqual(compute_average([-10, -20, -30]), -20.0)

    def test_average_large_numbers(self):
        self.assertEqual(compute_average([1000000, 2000000, 3000000]), 2000000.0)

    # ===== Không hợp lệ =====
    def test_average_invalid_type(self):
        with self.assertRaises(TypeError):
            compute_average("abc")

    def test_average_with_string_in_list(self):
        with self.assertRaises(TypeError):
            compute_average([1, "2", 3])

    def test_average_with_none_in_list(self):
        with self.assertRaises(TypeError):
            compute_average([1, None, 3])


if __name__ == "__main__":
    unittest.main()