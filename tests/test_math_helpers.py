import unittest
from src.math_helpers import factorial, divide

class TestMathHelpers(unittest.TestCase):
    def test_factorial_normal(self):
        self.assertEqual(factorial(5), 120)
        self.assertEqual(factorial(10), 3628800)

    def test_factorial_zero_one(self):
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(1), 1)

    def test_factorial_negative(self):
        with self.assertRaises(ValueError):
            factorial(-1)
        with self.assertRaises(ValueError):
            factorial(-5)

    def test_factorial_non_integer(self):
        with self.assertRaises(TypeError):
            factorial(3.5)
        with self.assertRaises(TypeError):
            factorial("5")

    def test_divide_normal(self):
        self.assertEqual(divide(10, 2), 5.0)
        self.assertEqual(divide(-4, 2), -2.0)

    def test_divide_zero_division(self):
        # TODO: implement zero-division handling
        self.assertEqual(divide(1, 0), None)

if __name__ == '__main__':
    unittest.main()
