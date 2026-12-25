def rotate_right(values: list[int], steps: int) -> list[int]:
    """Return a copy rotated right by steps; negative steps rotate left."""
    if not values:
        return []
    offset = steps % len(values)
    if offset == 0:
        return values.copy()
    return values[-offset:] + values[:-offset]
