# Binary Search Algorithm Implementation

def binary_search(lst, target):
    low = 0
    high = len(lst) - 1

    while low <= high:
        mid = (low + high) // 2
        if lst[mid] == target:
            return mid  # Target value found
        elif target < lst[mid]:
            high = mid - 1  # Search in the left half
        else:
            low = mid + 1  # Search in the right half

    return -1  # Target value not found

lst = [2, 3, 4, 5, 6, 7, 8]  # The list must be sorted for binary search
target_value = 6

result = binary_search(lst, target_value)
if result != -1:
    print(f"Target value {target_value} found at index {result}.")
else:
    print(f"Target value {target_value} not found in the list.")