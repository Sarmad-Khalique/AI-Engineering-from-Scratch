class Vocabulary:
    def __init__(self):
        self.word_to_idx = {
            "<unk>": 0,
            "<pad>": 1,
        }
        self.idx_to_word = {
            0: "<unk>",
            1: "<pad>",
        }
        self.word_count = {
            "<unk>": 0,
            "<pad>": 0,
        }
        self.idx = 2

    def add_word(self, word):
        if word not in self.word_to_idx:
            self.word_to_idx[word] = self.idx
            self.idx_to_word[self.idx] = word
            self.idx += 1
            self.word_count[word] = 1
        else:
            self.word_count[word] += 1
    
    def get_idx(self, word: str) -> int:
        if word not in self.word_to_idx:
            return self.word_to_idx["<unk>"]
        return self.word_to_idx[word]
    
    def get_word(self, idx: int) -> str:
        if idx not in self.idx_to_word:
            raise ValueError(f"Index {idx} not found in vocabulary")
        return self.idx_to_word[idx]

    def __len__(self) -> int:
        return len(self.word_to_idx)
