# Merge Sort

## 1. Introduction

Merge Sort is an efficient comparison-based sorting algorithm that uses the Divide and Conquer technique.

It repeatedly divides a list into smaller halves until each sublist contains zero or one element. These sublists are then merged in sorted order to produce the final sorted list.

## 2. Working

Merge Sort works in three main steps:

1. **Divide:** Divide the list into two halves.
2. **Conquer:** Recursively sort both halves.
3. **Combine:** Merge the two sorted halves into a single sorted list.

The process continues until the complete list is sorted.

## 3. Implementation

Python implementation is available in `merge_sort.py`.

The implementation uses two functions:

- `merge_sort()`: Recursively divides the list into smaller halves and sorts them.
- `merge()`: Combines two sorted lists into a single sorted list.

The implementation uses list slicing and creates a new merged list instead of modifying the original list.

## 4. Complexity Analysis

| Case | Time Complexity |
|---|---|
| Best Case | O(n log n) |
| Average Case | O(n log n) |
| Worst Case | O(n log n) |

**Space Complexity:** O(n)

## 5. Important Points

- Merge Sort uses the Divide and Conquer technique.
- It uses recursion to divide the list into smaller sublists.
- A list containing zero or one element is considered already sorted.
- The merge operation combines two sorted lists.
- It provides O(n log n) time complexity in all cases.
- It requires additional memory for merging.
- Merge Sort is a stable sorting algorithm when equal elements from the left list are selected first.
- It is suitable for sorting large datasets.