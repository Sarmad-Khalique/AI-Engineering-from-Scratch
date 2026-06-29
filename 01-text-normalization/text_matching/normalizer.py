import re


FILTER_WORDS = [
    "hi",
    "hello",
    "hey",
    "thank you",
    "could you get me",
    "could you please get me",
    "can i get",
    "could i get",
    "hmmm"
]

def remove_filter_words(txt: str) -> str:
    """
    Remove filter words from the text.
    """
    pattern = r"\b(?:{})\b".format(
        "|".join(map(re.escape, FILTER_WORDS))
    )

    txt = re.sub(pattern, '', txt)
    return txt

def normalize(txt: str) -> str:
    """
    Normalize the text by removing whitespaces, special characters, and converting to lowercase.
    """

    txt = txt.lower()
    txt = re.sub(r'[^a-z0-9\s]', '', txt)
    txt = remove_filter_words(txt)
    txt = re.sub(r'\s+', ' ', txt)
    return txt.strip()

def main():
    txt = "Hi, could you please get me a cup of coffee?"
    print(normalize(txt))

if __name__ == "__main__":
    main()