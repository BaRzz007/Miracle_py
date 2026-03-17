"""linkedlist.py
Implementation of a Singly Linked List.
"""
class Node:
    """Represents a single node in the linked list."""
    
    def __init__(self, data):
        self.data = data
        self.next = None
        
        class SinglyLinkedList:
            """Singly Linked List implementation."""
            def __init__(self):
                """Initialize an empty linked list,"""
                self.head = None
                
                def insert(self,data):
                    """Insert a new node at the end of the list."""
                    new_node = Node(data)
                    
                    if self.head is None:
                        self.head = new_node
                        return
                    
                    temp = self.head
                    while temp.next:
                        temp = temp.next
                        
                        temp.next = new_node
                        
                        def delete(self, key):
                            """Delete a node with the specified value."""
                            temp = self.head
                            
                            if temp and temp.data == key:
                                self.head = temp.next
                                return
                            
                            prev = None
                            while temp and temp.data != key:
                                prev = temp
                                temp = temp.next
                                
                                if temp is None:
                                    return
                                prev.next = temp.next
                                
                                def search(self, key):
                                    """Search for a value in the list."""
                                    temp = self.head
                                    
                                    while temp:
                                        if temp.data == key:
                                            return True
                                        temp = temp.next
                                        return False
                                    
                                    def display(self):
                                        """Display all elements in the list."""
                                        elements = []
                                        temp = self.head
                                        
                                        while temp:
                                            elements.append(temp.data)
                                            temp = temp.next
                                            
                                            return elements