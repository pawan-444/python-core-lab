# Binary Search

## 1. Introduction

Binary Search is an efficient searching algorithm used to find a particular element in a sorted list.

It works by repeatedly dividing the search space into two halves until the target element is found or the search space becomes empty.

**Important:** Binary Search requires the list to be sorted.

## 2. Working

1. Initialize two pointers: `low` and `high`.
2. Find the middle index using `mid`.
3. Compare the middle element with the target value.
4. If both are equal, return the index.
5. If the target is smaller, search in the left half.
6. If the target is greater, search in the right half.
7. Repeat until the element is found or `low` becomes greater than `high`.
8. Return `-1` if the target is not found.

## 3. Implementation

Python implementation is available in `binary_search.py`.

The implementation uses an iterative approach with a `while` loop and returns the index of the target if found; otherwise, it returns `-1`.

## 4. Complexity Analysis

| Case | Time Complexity |
|---|---|
| Best Case | O(1) |
| Average Case | O(log n) |
| Worst Case | O(log n) |

**Space Complexity:** O(1)

## 5. Important Points

- The input list must be sorted.
- The search space is divided into two halves in every iteration.
- Binary Search is more efficient than Linear Search for large sorted lists.
- It uses `low`, `high`, and `mid` to manage the search range.
- The iterative implementation uses constant auxiliary space.
- With duplicate elements, basic Binary Search does not necessarily return the first occurrence.