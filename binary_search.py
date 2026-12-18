def lower_bound(values: list[int], target: int) -> int:
    """Return the first index whose value is >= target, or len(values)."""
    left, right = 0, len(values)
    while left < right:
        middle = left + (right - left) // 2
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle
    return left
