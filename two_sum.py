def two_sum_indices(values: list[int], target: int) -> tuple[int, int] | None:
    """Return distinct indices whose values sum to target, or None."""
    first_index_by_value: dict[int, int] = {}
    for index, value in enumerate(values):
        complement = target - value
        if complement in first_index_by_value:
            return first_index_by_value[complement], index
        first_index_by_value.setdefault(value, index)
    return None
