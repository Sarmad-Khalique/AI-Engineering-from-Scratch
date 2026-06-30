import unittest
from vocabulary import Vocabulary

class TestVocabulary(unittest.TestCase):
    def setUp(self):
        self.vocabulary = Vocabulary()
    

    def tearDown(self):
        self.vocabulary = None

    def test_init(self):
        self.assertEqual(self.vocabulary.get_idx("<unk>"), 0)
        self.assertEqual(self.vocabulary.get_word(0), "<unk>")
        self.assertEqual(self.vocabulary.get_idx("<pad>"), 1)
        self.assertEqual(self.vocabulary.get_word(1), "<pad>")
        self.assertEqual(len(self.vocabulary), 2)

    def test_add_word(self):
        self.vocabulary.add_word("hello")
        self.assertEqual(self.vocabulary.get_idx("hello"), 2)
        self.assertEqual(self.vocabulary.get_word(2), "hello")
        self.assertEqual(len(self.vocabulary), 3)

    def test_get_idx(self):
        self.vocabulary.add_word("hello")
        self.assertEqual(self.vocabulary.get_idx("hello"), 2)
        self.assertEqual(self.vocabulary.get_word(2), "hello")
        self.assertEqual(len(self.vocabulary), 3)

    def test_get_word(self):
        self.vocabulary.add_word("hello")
        self.assertEqual(self.vocabulary.get_word(2), "hello")
        self.assertEqual(self.vocabulary.get_idx("hello"), 2)
        self.assertEqual(len(self.vocabulary), 3)
    
    def test_add_word_multiple_times(self):
        self.vocabulary.add_word("hello")
        self.vocabulary.add_word("hello")
        self.assertEqual(self.vocabulary.get_idx("hello"), 2)
        self.assertEqual(self.vocabulary.get_word(2), "hello")
        self.assertEqual(len(self.vocabulary), 3)
    
    def test_get_idx_with_unknown_word(self):
        self.assertEqual(self.vocabulary.get_idx("<unk>"), 0)
    
    def test_get_word_with_unknown_index(self):
        with self.assertRaises(ValueError):
            self.vocabulary.get_word(5)
    


if __name__ == "__main__":
    unittest.main()