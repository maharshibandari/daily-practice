def gcd(left: int, right: int) -> int:
    """Return the nonnegative greatest common divisor using Euclid's algorithm."""
    left, right = abs(left), abs(right)
    while right:
        left, right = right, left % right
    return left
