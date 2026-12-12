# Linear Search (Sequential Search or Naive Search)

## 1. Introduction

Linear Search, also known as Sequential Search or Naive Search, is a simple method for finding a particular value in a list.

It checks each element of the list one by one until it finds the target value or reaches the end of the list.

## 2. Working

1. Start from the first element of the list.
2. Compare the current element with the target value.
3. If the element matches, return `Index`.
4. Otherwise, move to the next element.
5. If the target is not found after checking all elements, return `False`.

## 3. Python Implementation

```python
lst = [5, 3, 8, 6, 2, 7, 4]

def linear_search(lst, target):
    for index in range(len(lst)):
        if lst[index] == target:
            return index
    return False


target_value = 6

if linear_search(lst, target_value):
    print(f"{target_value} is found in the list at index {result}.")
else:
    print(f"{target_value} is not found in the list.")
```

## 4. Complexity Analysis

| Case | Time Complexity |
|---|---|
| Best Case | O(1) |
| Average Case | O(n) |
| Worst Case | O(n) |

- **Best Case:** Target is found at the first position.
- **Average Case:** Several elements are checked before finding the target.
- **Worst Case:** Target is at the last position or is not present.

**Space Complexity:** O(1)

## 5. Important Points

- Linear Search works on both sorted and unsorted lists.
- It checks elements sequentially.
- It does not require any additional data structure.
- The function returns `Index` if the target exists, otherwise `False`.