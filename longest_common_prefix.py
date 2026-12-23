from collections.abc import Sequence


def longest_common_prefix(words: Sequence[str]) -> str:
    """Return the shared starting substring, or an empty string."""
    if not words:
        return ""

    prefix = words[0]
    for word in words[1:]:
        shared_length = 0
        limit = min(len(prefix), len(word))
        while shared_length < limit and prefix[shared_length] == word[shared_length]:
            shared_length += 1
        prefix = prefix[:shared_length]
        if not prefix:
            break

    return prefix
