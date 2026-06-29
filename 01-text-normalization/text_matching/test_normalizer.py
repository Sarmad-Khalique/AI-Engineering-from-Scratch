import unittest
from normalizer import normalize

class TestNormalizer(unittest.TestCase):
    def test_normalize(self):
        self.assertEqual(normalize("Hi, could you please get me a cup of coffee?"), "a cup of coffee")
        self.assertEqual(normalize("two chicken burgers and a coke"), "two chicken burgers and a coke")
        self.assertEqual(normalize("three chicken hmmm.... burgers and a coke"), "three chicken burgers and a coke")
        self.assertEqual(normalize("2 chicken burgers and a coke"), "2 chicken burgers and a coke")
        self.assertEqual(normalize("one chicken sandwich and a coke"), "one chicken sandwich and a coke")
        self.assertEqual(normalize("two chicken sandwiches and a coke"), "two chicken sandwiches and a coke")
        self.assertEqual(normalize("three hmmm. chicken sandwiches and a coke"), "three chicken sandwiches and a coke")

if __name__ == "__main__":
    unittest.main()