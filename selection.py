import random
from typing import List, Any


def _partition(arr: List[Any], left: int, right: int, pivot_index: int) -> int:
    """
    Partition arr[left:right+1] around arr[pivot_index] using Lomuto partition scheme.
    Returns the final index of the pivot.
    """
    pivot_value = arr[pivot_index]
    arr[pivot_index], arr[right] = arr[right], arr[pivot_index]
    store_index = left
    for i in range(left, right):
        if arr[i] < pivot_value:
            arr[store_index], arr[i] = arr[i], arr[store_index]
            store_index += 1
    arr[right], arr[store_index] = arr[store_index], arr[right]
    return store_index


def randomized_select(arr: List[Any], k: int) -> Any:
    """
    Randomized selection (Quickselect).
    Returns the k-th smallest element (0-based k) in expected O(n) time.
    Modifies the array in-place.
    """
    if not 0 <= k < len(arr):
        raise IndexError("k is out of bounds")

    left, right = 0, len(arr) - 1
    while True:
        if left == right:
            return arr[left]

        pivot_index = random.randint(left, right)
        pivot_index = _partition(arr, left, right, pivot_index)

        if k == pivot_index:
            return arr[k]
        if k < pivot_index:
            right = pivot_index - 1
        else:
            left = pivot_index + 1


def _median_of_five(arr: List[Any], left: int) -> Any:
    """
    Return the median of arr[left:left+5] (or fewer if near end),
    using simple sort on that small slice.
    """
    sub = arr[left:left + 5]
    sub.sort()
    return sub[len(sub) // 2]


def _select_pivot_median_of_medians(arr: List[Any], left: int, right: int) -> Any:
    """
    Deterministically select a good pivot using median-of-medians.
    Returns the pivot value.
    """
    n = right - left + 1
    if n <= 5:
        sub = arr[left:right + 1]
        sub.sort()
        return sub[n // 2]

    medians = []
    i = left
    while i <= right:
        medians.append(_median_of_five(arr, i))
        i += 5

    return deterministic_select(medians, len(medians) // 2)


def deterministic_select(arr: List[Any], k: int) -> Any:
    """
    Deterministic selection using Median-of-Medians.
    Returns the k-th smallest element (0-based k) in worst-case O(n) time.
    Does not guarantee to preserve original array ordering (it may be modified).
    """
    if not 0 <= k < len(arr):
        raise IndexError("k is out of bounds")

    def _select(left: int, right: int, index: int) -> Any:
        while True:
            if left == right:
                return arr[left]

            pivot_value = _select_pivot_median_of_medians(arr, left, right)
            pivot_index = next(i for i in range(left, right + 1) if arr[i] == pivot_value)
            pivot_index = _partition(arr, left, right, pivot_index)

            if index == pivot_index:
                return arr[index]
            if index < pivot_index:
                right = pivot_index - 1
            else:
                left = pivot_index + 1

    return _select(0, len(arr) - 1, k)


if __name__ == "__main__":
    sample = [7, 1, 5, 3, 9, 2]
    k_index = 2
    print("Randomized:", randomized_select(sample.copy(), k_index))
    print("Deterministic:", deterministic_select(sample.copy(), k_index))

