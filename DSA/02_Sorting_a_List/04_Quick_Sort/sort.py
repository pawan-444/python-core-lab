# Quick Sort implementation

def partition(lst, low, high):
    pivot = lst[low]  # Choose the first element as the pivot
    i = low
    for j in range(low + 1, high + 1):
        if lst[j] < pivot:
            i += 1
            lst[i], lst[j] = lst[j], lst[i]  # Swap elements to place smaller elements before the pivot
    lst[low], lst[i] = lst[i], lst[low]  # Place the pivot in its correct position
    
    return i  # Return the index of the pivot

def quick_sort(lst, low, high):
    if low < high:
        pivot_index = partition(lst, low, high)  # Partition the list and get the pivot index
        quick_sort(lst, low, pivot_index - 1)  # Recursively sort the left sublist
        quick_sort(lst, pivot_index + 1, high)  # Recursively sort the right sublist
        
    return lst  # Return the sorted list

lst = [10, 7, 8, 9, 1, 5]
sorted_lst = quick_sort(lst, 0, len(lst) - 1)
print("Sorted list:", sorted_lst)