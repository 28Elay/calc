import unittest

from calc import add, divide, multiply, power


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_power(self):
        self.assertEqual(power(2, 3), 8)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)
    
    def test_multiply(self):
        self.assertEqual(multiply(2, 3), 6)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(5, 0)
        


if __name__ == "__main__":
    unittest.main()