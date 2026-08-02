import unittest

from greet import greet


class TestGreet(unittest.TestCase):
    def test_greets_with_name(self):
        self.assertEqual(greet("World"), "Hello, World!")

    def test_greets_with_empty_name(self):
        self.assertEqual(greet(""), "Hello there!")


if __name__ == "__main__":
    unittest.main()
