import unittest
from hello import say_hello, add


class TestHello(unittest.TestCase):

    def test_say_hello(self):
        self.assertEqual(say_hello("World"), "Hello, World!")

    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)


if __name__ == "__main__":
    unittest.main()