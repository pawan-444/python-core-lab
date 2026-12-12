# Selection Sort Algorithm Implementation

def selection_sort(lst):
    n = len(lst)
    if n <= 1:
        return lst  # No need to sort if the list has 0 or 1 element
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if lst[j] < lst[min_index]:
                min_index = j
        lst[i], lst[min_index] = lst[min_index], lst[i]  # Swap the found minimum element with the first element
        
    return lst  # Return the sorted list

lst = [64, 25, 12, 22, 11]
sorted_lst = selection_sort(lst)
print("Sorted list:", sorted_lst)