import math

def indexed_search(arr, target):
    """
    Perform indexed/block search on a sorted list.
    Divides the list into blocks and searches in the appropriate block.
    """
    n = len(arr)
    if n == 0:
        return -1
    
    block_size = int(math.sqrt(n))
    
    block_index = 0
    while block_index < n and arr[block_index] < target:
        block_index += block_size
    
    start = max(0, block_index - block_size)
    end = min(block_index, n)
    
    for i in range(start, end):
        if arr[i] == target:
            return i + 1  
    
    return -1

my_list = [5, 10, 15, 20, 25, 30]
print(f"Sorted List: {my_list}")

try:
    element = int(input("Enter element: "))
    position = indexed_search(my_list, element)
    
    if position != -1:
        print("Element found")
    else:
        print("Element not found")
except ValueError:
    print("Please enter a valid integer")