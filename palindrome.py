def is_palindrome(text: str) -> bool:
    """Return whether alphanumeric characters read the same both ways."""
    normalized = "".join(character.casefold() for character in text if character.isalnum())
    return normalized == normalized[::-1]
