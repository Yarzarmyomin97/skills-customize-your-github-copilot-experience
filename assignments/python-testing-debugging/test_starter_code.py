import unittest

from starter_code import calculate_average, find_max_value, safe_divide, is_palindrome


class TestStarterCode(unittest.TestCase):

    def test_calculate_average_with_numbers(self):
        self.assertEqual(calculate_average([10, 20, 30]), 20)

    def test_calculate_average_empty_list(self):
        self.assertEqual(calculate_average([]), 0)

    def test_find_max_value_with_negative_numbers(self):
        self.assertEqual(find_max_value([-10, -5, -1]), -1)

    def test_safe_divide_with_nonzero_divisor(self):
        self.assertEqual(safe_divide(10, 2), 5)

    def test_safe_divide_by_zero(self):
        self.assertIsNone(safe_divide(10, 0))

    def test_is_palindrome_true(self):
        self.assertTrue(is_palindrome("Racecar"))

    def test_is_palindrome_false(self):
        self.assertFalse(is_palindrome("Python"))


if __name__ == "__main__":
    unittest.main()
