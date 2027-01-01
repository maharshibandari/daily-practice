from collections.abc import Sequence


def merge_sorted_lists(left: Sequence[int], right: Sequence[int]) -> list[int]:
    """Merge two nondecreasing lists into a new list, preserving duplicates."""
    merged: list[int] = []
    left_index = right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged
