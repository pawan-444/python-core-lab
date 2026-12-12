# Selection Sort

## 1. Introduction

Selection Sort is a simple comparison-based sorting algorithm that sorts a list by repeatedly finding the minimum element from the unsorted portion and placing it at the beginning.

It arranges elements in ascending order by selecting the smallest element in each pass.

## 2. Working

1. Start from the first element of the list.
2. Assume the current element is the minimum.
3. Compare it with all remaining elements.
4. Update the minimum index whenever a smaller element is found.
5. Swap the minimum element with the element at the current position.
6. Repeat the process for the remaining unsorted portion.
7. Continue until the list is sorted.

## 3. Implementation

Python implementation is available in `selection_sort.py`.

The implementation uses nested `for` loops to find the minimum element and swaps it with the element at the current position.

It modifies the original list (in-place) and returns the sorted list.

## 4. Complexity Analysis

| Case | Time Complexity |
|---|---|
| Best Case | O(n²) |
| Average Case | O(n²) |
| Worst Case | O(n²) |

**Space Complexity:** O(1)

## 5. Important Points

- Selection Sort is a comparison-based sorting algorithm.
- It works by selecting the minimum element in each pass.
- It performs sorting in-place.
- It requires at most n-1 meaningful swaps.
- Its time complexity remains O(n²), even if the list is already sorted.
- Standard Selection Sort is not stable.