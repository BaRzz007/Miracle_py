"""
main.py
Demonstrates interaction between Stack, Queue and Linked List.
"""

from stack import Stack
from queue import Queue
from linkedlist import SinglyLinkedList

def main():
    print("Software Construction (SEN306 Lab): Data Structures Application ===\n")
    
    #Initialize structures
    undo_stack = Stack()
    task_queue = Queue()
    task_history = SinglyLinkedList()
    
    #Add tasks to queue
    print("Adding tasks to queue...")
    task_queue.enqueue("print document")
    task_queue.enqueue("Send email")
    task_queue.enqueue("Backup files")
    
    print ("Current Queue:", task_queue.display())
    print()
    
    #Process tasks
    print("Processing tasks...\n")
    
    while not task_queue.is_empty():
        task = task_queue.dequeue()
        print ("Processing:", task)
        
        #Push to stack for undo options
        undo_stack.push(task)
        
        print("\nundo last action using Stack:")
        last_action = undo_stack.pop()
        print("Last action undone:", last_action)
        
        print("\mRemaining Stack:")
        print(undo_stack.display())
        
        if __name__ == "__main__":
            main()