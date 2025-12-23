import unittest
from calculator import compute_average


class TestCalcAverage(unittest.TestCase):
    """Test cases for compute_average function"""

    # ========== Test dữ liệu hợp lệ ==========
    
    def test_average_positive_integers(self):
        """Test với danh sách số nguyên dương"""
        scores = [10, 20, 30, 40, 50]
        result = compute_average(scores)
        self.assertEqual(result, 30.0)
    
    def test_average_positive_floats(self):
        """Test với danh sách số thực dương"""
        scores = [10.5, 20.5, 30.5]
        result = compute_average(scores)
        self.assertAlmostEqual(result, 20.5, places=2)
    
    def test_average_mixed_integers_floats(self):
        """Test với danh sách hỗn hợp số nguyên và số thực"""
        scores = [10, 20.5, 30, 40.75]
        result = compute_average(scores)
        self.assertAlmostEqual(result, 25.3125, places=2)
    
    def test_average_negative_numbers(self):
        """Test với danh sách số âm"""
        scores = [-10, -20, -30]
        result = compute_average(scores)
        self.assertEqual(result, -20.0)
    
    def test_average_mixed_positive_negative(self):
        """Test với danh sách hỗn hợp số dương và số âm"""
        scores = [10, -20, 30, -40]
        result = compute_average(scores)
        self.assertEqual(result, -5.0)
    
    def test_average_with_zeros(self):
        """Test với danh sách chứa số 0"""
        scores = [0, 10, 20, 0]
        result = compute_average(scores)
        self.assertEqual(result, 7.5)
    
    def test_average_all_zeros(self):
        """Test với danh sách toàn số 0"""
        scores = [0, 0, 0, 0]
        result = compute_average(scores)
        self.assertEqual(result, 0.0)
    
    def test_average_single_element(self):
        """Test với danh sách chỉ có 1 phần tử"""
        scores = [42]
        result = compute_average(scores)
        self.assertEqual(result, 42.0)
    
    def test_average_large_numbers(self):
        """Test với số lớn"""
        scores = [1000000, 2000000, 3000000]
        result = compute_average(scores)
        self.assertEqual(result, 2000000.0)
    
    def test_average_small_numbers(self):
        """Test với số nhỏ"""
        scores = [0.001, 0.002, 0.003]
        result = compute_average(scores)
        self.assertAlmostEqual(result, 0.002, places=3)
    
    def test_average_decimal_precision(self):
        """Test độ chính xác với số thập phân"""
        scores = [1, 2, 3]
        result = compute_average(scores)
        self.assertEqual(result, 2.0)
        self.assertIsInstance(result, float)

    # ========== Test dữ liệu biên ==========
    
    def test_average_empty_list(self):
        """Test với danh sách rỗng - trường hợp biên"""
        scores = []
        result = compute_average(scores)
        self.assertEqual(result, 0)
    
    def test_average_two_elements(self):
        """Test với danh sách có 2 phần tử"""
        scores = [10, 20]
        result = compute_average(scores)
        self.assertEqual(result, 15.0)
    
    def test_average_very_large_list(self):
        """Test với danh sách rất dài"""
        scores = [1] * 1000
        result = compute_average(scores)
        self.assertEqual(result, 1.0)
    
    def test_average_repeating_values(self):
        """Test với các giá trị lặp lại"""
        scores = [5, 5, 5, 5, 5]
        result = compute_average(scores)
        self.assertEqual(result, 5.0)
    
    def test_average_extreme_values(self):
        """Test với giá trị cực trị"""
        scores = [1, 999999, 0.0001]
        result = compute_average(scores)
        expected = (1 + 999999 + 0.0001) / 3
        self.assertAlmostEqual(result, expected, places=4)

    # ========== Test dữ liệu không hợp lệ ==========
    
    def test_average_with_none(self):
        """Test với None - sẽ gây lỗi"""
        with self.assertRaises(TypeError):
            compute_average(None)
    
    def test_average_with_string(self):
        """Test với chuỗi thay vì danh sách - sẽ gây lỗi"""
        with self.assertRaises(TypeError):
            compute_average("10, 20, 30")
    
    def test_average_with_integer(self):
        """Test với số nguyên thay vì danh sách - sẽ gây lỗi"""
        with self.assertRaises(TypeError):
            compute_average(10)
    
    def test_average_with_strings_in_list(self):
        """Test với chuỗi trong danh sách - sẽ gây lỗi"""
        with self.assertRaises(TypeError):
            compute_average([10, "20", 30])
    
    def test_average_with_none_in_list(self):
        """Test với None trong danh sách - sẽ gây lỗi"""
        with self.assertRaises(TypeError):
            compute_average([10, None, 30])
    
    def test_average_with_dict(self):
        """Test với dictionary thay vì danh sách - sẽ gây lỗi"""
        with self.assertRaises(TypeError):
            compute_average({"a": 10, "b": 20})
    
    def test_average_with_list_of_lists(self):
        """Test với danh sách chứa danh sách - sẽ gây lỗi"""
        with self.assertRaises(TypeError):
            compute_average([[10, 20], [30, 40]])


if __name__ == '__main__':
    unittest.main()
