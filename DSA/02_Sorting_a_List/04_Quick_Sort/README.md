# Quick Sort

## 1. Introduction

Quick Sort is an efficient comparison-based sorting algorithm that uses the Divide and Conquer technique.

It selects an element called the pivot and partitions the list so that smaller elements are placed before the pivot and greater or equal elements are placed after it.

The process is repeated recursively until the entire list is sorted.

## 2. Working

Quick Sort works in three main steps:

1. **Pivot Selection:** Select an element from the list as the pivot.
2. **Partitioning:** Rearrange elements so that smaller elements appear before the pivot and greater or equal elements appear after it.
3. **Recursion:** Recursively sort the left and right portions of the list.

The pivot reaches its correct sorted position after partitioning.

## 3. Implementation

Python implementation is available in `quick_sort.py`.

The implementation uses two functions:

- `partition()`: Selects the first element as the pivot, rearranges the elements around it, and returns its final index.
- `quick_sort()`: Recursively sorts the left and right portions using the pivot index.

The implementation uses an in-place partitioning approach and modifies the original list.

## 4. Complexity Analysis

| Case | Time Complexity |
|---|---|
| Best Case | O(n log n) |
| Average Case | O(n log n) |
| Worst Case | O(n²) |

**Auxiliary Space Complexity:**
- Average Case: O(log n)
- Worst Case: O(n)

## 5. Important Points

- Quick Sort uses the Divide and Conquer technique.
- It uses a pivot to partition the list.
- The implementation selects the first element as the pivot.
- Partitioning places the pivot at its correct sorted position.
- The algorithm uses recursion to sort the remaining portions.
- It modifies the original list in-place.
- Quick Sort is generally not a stable sorting algorithm.
- Its average-case time complexity is O(n log n).
- Poorly balanced partitions can result in O(n²) worst-case complexity.