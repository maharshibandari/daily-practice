def next_greater_values(values: list[int]) -> list[int | None]:
    """For each value, return the first greater value to its right, or None."""
    result: list[int | None] = [None] * len(values)
    waiting: list[int] = []

    for index, value in enumerate(values):
        while waiting and values[waiting[-1]] < value:
            result[waiting.pop()] = value
        waiting.append(index)

    return result
