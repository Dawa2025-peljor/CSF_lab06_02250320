from collections import deque

class Queue:
    """
    Queue implementation using collections.deque.
    FIFO (First In, First Out) data structure.
    """
    def __init__(self):
        self.items = deque()
    
    def enqueue(self, item):
        """Add an element to the rear of the queue."""
        self.items.append(item)
        print(f"Enqueued: {item}")
    
    def dequeue(self):
        """Remove and return the front element."""
        if not self.is_empty():
            return self.items.popleft()
        return None
    
    def front(self):
        """Return the front element without removing it."""
        if not self.is_empty():
            return self.items[0]
        return None
    
    def rear(self):
        """Return the rear element without removing it."""
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def is_empty(self):
        """Check if the queue is empty."""
        return len(self.items) == 0
    
    def size(self):
        """Return the number of elements in the queue."""
        return len(self.items)
    
    def display(self):
        """Display all elements in the queue."""
        print(f"Queue (front to rear): {list(self.items)}")
    
    def to_list(self):
        """Convert queue to list."""
        return list(self.items)

def linear_search_queue(queue, target):
    """
    Perform linear search on queue elements.
    Returns the position (1-indexed) if found, else returns -1.
    """
    queue_list = queue.to_list()
    
    for i in range(len(queue_list)):
        if queue_list[i] == target:
            return i + 1  
    
    return -1
print("=== Queue Implementation and Searching ===\n")

my_queue = Queue()

print("Inserting elements into queue:")
my_queue.enqueue(5)
my_queue.enqueue(10)
my_queue.enqueue(15)
my_queue.enqueue(20)
my_queue.enqueue(25)
my_queue.enqueue(30)

print(f"\nQueue size: {my_queue.size()}")
my_queue.display()
print(f"\n--- Linear Search ---")
try:
    element = int(input("Enter element to search: "))
    position = linear_search_queue(my_queue, element)
    
    if position != -1:
        print(f"Element found at position {position} in the queue")
    else:
        print("Element not found in the queue")
except ValueError:
    print("Please enter a valid integer")

print(f"\nDemonstrating queue operations:")
print(f"Front element: {my_queue.front()}")
print(f"Rear element: {my_queue.rear()}")

print("\nDequeuing elements:")
while not my_queue.is_empty():
    dequeued = my_queue.dequeue()
    print(f"Dequeued: {dequeued}")