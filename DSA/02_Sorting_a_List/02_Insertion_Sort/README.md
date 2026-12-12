# Insertion Sort

## 1. Introduction

Insertion Sort is a simple comparison-based sorting algorithm that builds a sorted list one element at a time.

It works by comparing each element with the previous elements and moving it towards the left until it reaches its correct position.

## 2. Working

1. Start from the second element of the list.
2. Compare the current element with the previous element.
3. If the current element is smaller, swap their positions.
4. Continue comparing and swapping with previous elements until the correct position is reached.
5. Repeat the process for all remaining elements.
6. The list becomes sorted after all elements are processed.

## 3. Implementation

Python implementation is available in `insertion_sort.py`.

The implementation uses nested iteration through a `for` loop and a `while` loop.

It uses adjacent swapping to move elements towards their correct positions. The original list is modified in-place, and the sorted list is returned.

## 4. Complexity Analysis

| Case | Time Complexity |
|---|---|
| Best Case | O(n) |
| Average Case | O(n²) |
| Worst Case | O(n²) |

**Space Complexity:** O(1)

## 5. Important Points

- Insertion Sort is a comparison-based sorting algorithm.
- It builds the sorted portion one element at a time.
- It uses adjacent comparisons and swapping.
- It is an in-place sorting algorithm.
- It is stable because equal elements maintain their relative order.
- It performs efficiently on small and nearly sorted lists.
- Its best-case time complexity is O(n), while its worst-case complexity is O(n²).