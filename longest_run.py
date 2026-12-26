from collections.abc import Iterable


def longest_run_of_ones(bits: Iterable[int]) -> int:
    """Return the longest consecutive run of 1s in a 0/1 iterable."""
    longest = current = 0
    for bit in bits:
        if bit not in (0, 1):
            raise ValueError(f"expected 0 or 1, got {bit!r}")
        if bit == 1:
            current += 1
            longest = max(longest, current)
        else:
            current = 0
    return longest
