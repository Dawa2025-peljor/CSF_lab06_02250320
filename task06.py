recursive_call_count = 0

def fibonacci_iterative(n):
    """
    Calculate Fibonacci number using iteration.
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    
    a, b = 0, 1
    for i in range(2, n + 1):
        a, b = b, a + b
    return b

def fibonacci_recursive(n):
    """
    Calculate Fibonacci number using recursion.
    Time Complexity: O(2^n) - exponential
    Space Complexity: O(n) due to call stack
    """
    global recursive_call_count
    recursive_call_count += 1
    
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

def fibonacci_memoized(n, memo={}):
    """
    Optimized Fibonacci using memoization (dynamic programming).
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if n in memo:
        return memo[n]
    
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    
    memo[n] = fibonacci_memoized(n - 1, memo) + fibonacci_memoized(n - 2, memo)
    return memo[n]
try:
    import time
    
    num = int(input("Enter Fibonacci position (n): "))
    
    if num < 0:
        print("Please enter a non-negative number")
    else:
        start_time = time.time()
        iter_result = fibonacci_iterative(num)
        iter_time = time.time() - start_time
        recursive_call_count = 0
        start_time = time.time()
        rec_result = fibonacci_recursive(num)
        rec_time = time.time() - start_time
        start_time = time.time()
        mem_result = fibonacci_memoized(num)
        mem_time = time.time() - start_time
        
        print(f"\nFibonacci({num}) = {iter_result}")
        print(f"\n--- Performance Comparison ---")
        print(f"Iterative: {iter_result} (Time: {iter_time:.6f}s)")
        print(f"Recursive: {rec_result} (Calls: {recursive_call_count}, Time: {rec_time:.6f}s)")
        print(f"Memoized: {mem_result} (Time: {mem_time:.6f}s)")
        
        print(f"\n--- Efficiency Analysis ---")
        print(f"Recursive made {recursive_call_count} function calls")
        print("Recursive is inefficient for n > 30 due to exponential growth")
        print("Iterative is much faster for large n")
        
except ValueError:
    print("Please enter a valid integer")