import unittest

from division_case import divide


class DivisionContractTests(unittest.TestCase):
    def test_divide_positive(self):
        self.assertEqual(divide(8, 2), 4)

    def test_divide_fraction(self):
        self.assertAlmostEqual(divide(7, 2), 3.5)

    def test_divide_negative(self):
        self.assertEqual(divide(-6, 2), -3)

    def test_divide_zero_numerator(self):
        self.assertEqual(divide(0, 5), 0)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(5, 0)

    def test_divide_zero_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(0, 0)


if __name__ == "__main__":
    unittest.main()
