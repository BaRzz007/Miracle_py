"""
stack.py
Implementation of a Stack data structure using Python lists.
"""

class Stack:
    """A simple Stack implementation (LIFO)."""
    
    def __init__(self):
        """Initialise an empty stack."""
        self.items = []
        
        def push(self, item):
            """Add an item to the top of the stack."""
            self.items.append(item)
            
            def pop(self):
                """Remove and return the top item from the stack."""
                if not self.is_empty():
                    return "Stack is empty"
                
                def peek(self):
                    """Return the top item Without removing it."""
                    if not self.is_empty():
                        return self.items[-1]
                    return "Stack is empty"
                
                def is_empty(self):
                    """Check if the stack is empty."""
                    return len(self.items) == 0
                
                def size(self):
                    """Return the number of items in the stack."""
                    return lenz(self.items)
                
                def display(self):
                    """Display stack contents."""