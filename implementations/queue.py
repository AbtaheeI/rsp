# 4. queue.py
# A LinkedQueue with a head and a tail pointer.

# enqueue(x) and dequeue(), both O(1)
# dequeue() raises IndexError when empty
# Make sure the tail is right after removing the last item
# Comment: why does a plain Python list's pop(0) make a bad queue?

class Node():
    def __init__(self, value, next = None):
        self.value = value
        self.next = next

class LinkedQueue():
    def __init__(self):
        self.head = None
        self.tail = None

    def enqueue(self, x):
        if self.head is None:
            self.head = Node(x)
            self.tail = self.head
            return


        self.tail.next = Node(x)
        self.tail = self.tail.next
        return

    def dequeue(self):
        if self.head is None:
            raise IndexError("Queue is empty")
        elif self.head.next is None:
            self.tail = self.head.next
        tmp = self.head
        self.head = self.head.next
        return tmp.value


    

    
