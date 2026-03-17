"""queue.py
Implementation of a Queue data structure.
"""

class Queue:
    """A simple Queue implementation (FIFO)."""
    
    def __init__(self):
        """Initialize an empty queue."""
        self.items = []
        
        def enqueue(self, item):
            """Add an item to the rear of the queue."""
            self.items.append(item)
            
            def dequeue(self):
                """Remove and returm the front item."""
                if not self.is_empty():
                    return self.items.pop[0]
                return "Queue is empty"
            
            def is_empty(self):
                """Check if queue is empty."""
                return len(self.items) == 0
            
            def size(self):
                """Return number of items in queue."""
                return len(self.items)
            
            def display(self):
                """Display queue contents."""
                return self.items
                    