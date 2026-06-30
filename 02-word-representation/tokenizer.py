from vocabulary import Vocabulary

def tokenize(text: str, vocabulary: Vocabulary) -> list[int]:
    """
    Tokenize the text into a list of indices.
    """
    words = text.split()
    indices = [vocabulary.get_idx(word) for word in words]
    return indices

def detokenize(indices: list[int], vocabulary: Vocabulary) -> str:
    """
    Detokenize the indices into a text.
    """
    words = [vocabulary.get_word(idx) for idx in indices]
    return " ".join(words)

if __name__ == "__main__":
    vocabulary = Vocabulary()
    input_text = "cats and dogs"
    vocabulary.add_word("cats")
    vocabulary.add_word("and")
    vocabulary.add_word("dogs")
    indices = tokenize(input_text, vocabulary)
    print(indices)
    print(detokenize(indices, vocabulary))