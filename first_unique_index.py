from collections import Counter


def first_unique_index(text: str) -> int:
    """Return the index of the first character that occurs once, or -1."""
    counts = Counter(text)
    for index, character in enumerate(text):
        if counts[character] == 1:
            return index
    return -1
