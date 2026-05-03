def selection_sort_trace(arr):
    """
    Sort a list using selection sort and display the list after each pass.
    """
    n = len(arr)
    
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        print(f"Pass {i + 1}: {arr}")
    
    return arr
original_list = [64, 25, 12, 22, 11]
print(f"Original List: {original_list}")
print("\nTracing Selection Sort:")
sorted_list = selection_sort_trace(original_list.copy())