from collections.abc import Iterable


def count_subarrays_with_sum(values: Iterable[int], target: int) -> int:
    """Count contiguous subarrays whose values sum to target."""
    prefix_frequency = {0: 1}
    prefix_sum = total = 0

    for value in values:
        prefix_sum += value
        total += prefix_frequency.get(prefix_sum - target, 0)
        prefix_frequency[prefix_sum] = prefix_frequency.get(prefix_sum, 0) + 1

    return total
