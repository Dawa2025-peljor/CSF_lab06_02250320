def factorial_iterative(n):
    """
    Calculate factorial using iteration (loop).
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if n < 0:
        return None
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def factorial_recursive(n):
    """
    Calculate factorial using recursion.
    Time Complexity: O(n)
    Space Complexity: O(n) due to recursive call stack
    """
    if n < 0:
        return None
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)
try:
    num = int(input("Enter number: "))
    
    if num < 0:
        print("Factorial is not defined for negative numbers")
    else:
        iterative_result = factorial_iterative(num)
        recursive_result = factorial_recursive(num)
        
        print(f"Iterative factorial = {iterative_result}")
        print(f"Recursive factorial = {recursive_result}")
except ValueError:
    print("Please enter a valid integer")