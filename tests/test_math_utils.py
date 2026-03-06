import unittest

from src.math_utils import clamp


class ClampTests(unittest.TestCase):
    def test_returns_minimum_when_value_is_too_small(self) -> None:
        self.assertEqual(clamp(-3, 0, 10), 0)

    def test_returns_value_when_value_is_in_range(self) -> None:
        self.assertEqual(clamp(6, 0, 10), 6)

    def test_returns_maximum_when_value_is_too_large(self) -> None:
        self.assertEqual(clamp(16, 0, 10), 10)

    def test_raises_when_minimum_is_greater_than_maximum(self) -> None:
        with self.assertRaises(ValueError):
            clamp(1, 5, 3)


if __name__ == "__main__":
    unittest.main()
