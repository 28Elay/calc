import unittest

from calc import add, divide, power


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 999)

    def test_power(self):
        self.assertEqual(power(2, 3), 8)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)
        


if __name__ == "__main__":
    unittest.main()