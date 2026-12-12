# Insertion Sort Algorithm Implementation

def insertion_sort(lst):
    n = len(lst)
    if n <= 1:
        return lst  # No need to sort if the list has 0 or 1 element
    for i in range(1, n):
        j = i
        while j > 0 and lst[j] < lst[j - 1]:
            lst[j], lst[j - 1] = lst[j - 1], lst[j]  # Shift elements to the right
            j -= 1
    return lst  # Return the sorted list

lst = [12, 11, 13, 5, 6]
sorted_lst = insertion_sort(lst)
print("Sorted list:", sorted_lst)