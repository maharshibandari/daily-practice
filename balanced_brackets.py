_PAIRS = {')': '(', ']': '[', '}': '{'}
_OPENERS = frozenset(_PAIRS.values())


def has_balanced_brackets(text: str) -> bool:
    """Check whether (), [] and {} are balanced and correctly nested."""
    stack: list[str] = []
    for character in text:
        if character in _OPENERS:
            stack.append(character)
        elif character in _PAIRS:
            if not stack or stack.pop() != _PAIRS[character]:
                return False
    return not stack
