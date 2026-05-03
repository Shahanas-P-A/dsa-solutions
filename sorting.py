"""
Sorting — DSA Solutions
========================
Implementations of classic sorting algorithms with complexity analysis.
"""

from typing import List


# ────────────────────────────────────────────
# 1. Bubble Sort
# ────────────────────────────────────────────
def bubble_sort(arr: List[int]) -> List[int]:
    """
    Repeatedly swap adjacent elements that are out of order.

    Time  : O(n^2) average/worst  |  O(n) best (early-exit)
    Space : O(1)
    Stable: Yes
    """
    arr = arr[:]
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


# ────────────────────────────────────────────
# 2. Selection Sort
# ────────────────────────────────────────────
def selection_sort(arr: List[int]) -> List[int]:
    """
    Find the minimum in each pass and place it at the front.

    Time  : O(n^2) always
    Space : O(1)
    Stable: No
    """
    arr = arr[:]
    for i in range(len(arr)):
        min_idx = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


# ────────────────────────────────────────────
# 3. Insertion Sort
# ────────────────────────────────────────────
def insertion_sort(arr: List[int]) -> List[int]:
    """
    Build a sorted prefix by inserting each element in its correct position.

    Time  : O(n^2) average/worst  |  O(n) best (nearly sorted)
    Space : O(1)
    Stable: Yes
    """
    arr = arr[:]
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


# ────────────────────────────────────────────
# 4. Merge Sort
# ────────────────────────────────────────────
def merge_sort(arr: List[int]) -> List[int]:
    """
    Divide-and-conquer: split into halves, sort, then merge.

    Time  : O(n log n) always
    Space : O(n)
    Stable: Yes
    """
    if len(arr) <= 1:
        return arr[:]
    mid = len(arr) // 2
    left  = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]


# ────────────────────────────────────────────
# 5. Quick Sort
# ────────────────────────────────────────────
def quick_sort(arr: List[int]) -> List[int]:
    """
    Partition around a pivot; recursively sort each partition.

    Time  : O(n log n) average  |  O(n^2) worst (sorted input + bad pivot)
    Space : O(log n) average  (recursion stack)
    Stable: No
    """
    if len(arr) <= 1:
        return arr[:]
    pivot = arr[len(arr) // 2]
    left   = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right  = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)


# ────────────────────────────────────────────
# 6. Heap Sort
# ────────────────────────────────────────────
def heap_sort(arr: List[int]) -> List[int]:
    """
    Build a max-heap, then repeatedly extract the maximum.

    Time  : O(n log n) always
    Space : O(1)  (in-place heapify)
    Stable: No
    """
    arr = arr[:]
    n = len(arr)

    def heapify(n: int, i: int):
        largest = i
        l, r = 2 * i + 1, 2 * i + 2
        if l < n and arr[l] > arr[largest]:
            largest = l
        if r < n and arr[r] > arr[largest]:
            largest = r
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            heapify(n, largest)

    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(i, 0)
    return arr


# ────────────────────────────────────────────
# 7. Counting Sort (non-negative integers)
# ────────────────────────────────────────────
def counting_sort(arr: List[int]) -> List[int]:
    """
    Sort non-negative integers by counting occurrences.

    Time  : O(n + k)  k = max value
    Space : O(k)
    Stable: Yes
    """
    if not arr:
        return []
    k = max(arr)
    count = [0] * (k + 1)
    for num in arr:
        count[num] += 1
    result = []
    for num, freq in enumerate(count):
        result.extend([num] * freq)
    return result


# ────────────────────────────────────────────
# Quick self-test
# ────────────────────────────────────────────
if __name__ == "__main__":
    data = [64, 34, 25, 12, 22, 11, 90]
    expected = sorted(data)

    assert bubble_sort(data)    == expected
    assert selection_sort(data) == expected
    assert insertion_sort(data) == expected
    assert merge_sort(data)     == expected
    assert quick_sort(data)     == expected
    assert heap_sort(data)      == expected
    assert counting_sort(data)  == expected

    print("✅ All sorting tests passed.")
