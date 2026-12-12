# Linear search or sequential search is a simple method for finding a particular value in a list. It checks each element of the list one by one until it finds the target value or reaches the end of the list.

lst = [5, 3, 8, 6, 2, 7, 4]

def linear_search(lst, target):
    for index in range(len(lst)):
        if lst[index] == target:
            return index  # Return the index if the target value is found
    return -1  # Return -1 if the target value is not found

target_value = 6
result = linear_search(lst, target_value)
if result != -1:
    print(f"{target_value} is found in the list at index {result}.")
else:
    print(f"{target_value} is not found in the list.")
