# Quick Sort Algorithm (Deterministic and Randomized Variants)
# Deterministic: Time O(n log n) average, O(n²) worst | Space O(log n) to O(n)
# Randomized: Time O(n log n) expected | Space O(log n) expected

import random


def partition_deterministic(arr, low, high):
    """
    Deterministic partition with last element as pivot
    Time Complexity: O(n) where n = high - low + 1
    Space Complexity: O(1) - In-place partitioning
    """
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[high], arr[i + 1] = arr[i + 1], arr[high]
    return i + 1


def partition_randomized(arr, low, high):
    """
    Randomized partition with random pivot selection
    Time Complexity: O(n) - Random selection O(1) + single pass O(n)
    Space Complexity: O(1) - In-place partitioning
    """
    pivot_index = random.randint(low, high)
    arr[high], arr[pivot_index] = arr[pivot_index], arr[high]
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quickSortDeterministic(arr, low, high):
    """
    Deterministic Quick Sort using last element as pivot
    Time Complexity:
        - Best/Average: O(n log n) - Balanced partitions
        - Worst: O(n²) - Already sorted with last element pivot
    Space Complexity: O(log n) to O(n) - Recursion stack depth
    """
    if low < high:
        p = partition_deterministic(arr, low, high)
        quickSortDeterministic(arr, low, p - 1)
        quickSortDeterministic(arr, p + 1, high)
    return arr


def quickSortRandomized(arr, low, high):
    """
    Randomized Quick Sort with random pivot selection
    Time Complexity: O(n log n) expected - Random pivot reduces worst case probability
    Space Complexity: O(log n) expected - Average recursion depth with random pivots
    """
    if low < high:
        p = partition_randomized(arr, low, high)
        quickSortDeterministic(arr, low, p - 1)
        quickSortDeterministic(arr, p + 1, high)
    return arr


arr = [15, 10, 2, 5, 33]
arr = quickSortDeterministic(arr, 0, len(arr) - 1)
print(arr)
arr = [15, 10, 2, 5, 33]
print(quickSortRandomized(arr, 0, len(arr) - 1))
