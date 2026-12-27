from collections.abc import Sequence


def insertion_index(values: Sequence[int], target: int) -> int:
    """Return the leftmost index to insert target into a sorted sequence."""
    low, high = 0, len(values)
    while low < high:
        middle = low + (high - low) // 2
        if values[middle] < target:
            low = middle + 1
        else:
            high = middle
    return low
