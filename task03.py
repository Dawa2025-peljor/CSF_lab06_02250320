def selection_sort(arr):
    """
    Sort a list in ascending order using selection sort algorithm.
    """
    n = len(arr)
    
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    
    return arr

original_list = [64, 25, 12, 22, 11]
print(f"Original List: {original_list}")

sorted_list = selection_sort(original_list.copy())
print(f"Sorted List: {sorted_list}")