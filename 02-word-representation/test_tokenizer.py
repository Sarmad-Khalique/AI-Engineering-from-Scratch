import unittest
from vocabulary import Vocabulary
from tokenizer import tokenize, detokenize

class TestTokenizer(unittest.TestCase):
    def setUp(self):
        self.vocabulary = Vocabulary()
    
    def tearDown(self):
        self.vocabulary = None
    
    def test_tokenize(self):
        self.vocabulary.add_word("hello")
        self.vocabulary.add_word("world")
        input_text = "hello world"
        expected_indices = [2, 3]
        self.assertEqual(tokenize(input_text, self.vocabulary), expected_indices)

    def test_tokenize_with_unknown_words(self):
        self.vocabulary.add_word("hello")
        self.vocabulary.add_word("world")
        input_text = "hello world unknown"
        expected_indices = [2, 3, 0]
        self.assertEqual(tokenize(input_text, self.vocabulary), expected_indices)
    
    def test_tokenize_with_multiple_spaces(self):
        self.vocabulary.add_word("hello")
        self.vocabulary.add_word("world")
        input_text = "hello   world"
        expected_indices = [2, 3]
        self.assertEqual(tokenize(input_text, self.vocabulary), expected_indices)
    
    def test_detokenize(self):
        self.vocabulary.add_word("cats")
        self.vocabulary.add_word("and")
        self.vocabulary.add_word("dogs")
        indices = [2, 3, 4]
        expected_text = "cats and dogs"
        self.assertEqual(detokenize(indices, self.vocabulary), expected_text)

if __name__ == "__main__":
    unittest.main()