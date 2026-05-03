def linear_search(arr, target):
    """
    Perform linear search to find an element in a list.
    Returns the index (position) if found, else returns -1.
    """
    for i in range(len(arr)):
        if arr[i] == target:
            return i + 1  
    return -1
D_list = [10, 20, 30, 40, 50]
print(f"List: {D_list}")

try:
    element = int(input("Enter element to search: "))
    position = linear_search(D_list, element)
    
    if position != -1:
        print(f"Element found at position {position}")
    else:
        print("Element not found")
except ValueError:
    print("Please enter a valid integer")