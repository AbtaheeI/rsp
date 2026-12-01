# 2. linked_list_basic.py
# A Node class (value and next) and a LinkedList class with:

# - insert_front(x)
# - search(x): returns the node or None
# - delete(x): removes the first node with that value. Make sure deleting the head works.
# - __len__

class Node():
    def __init__(self, value, next = None):
        self.value = value
        self.next = next
    
    def __repr__(self):
        return f"Node({self.value})"

class LinkedList():
    def __init__(self):
        self.head = None

    def insert_front(self, x):
        tmp = self.head
        self.head = Node(x, tmp)

    def search(self, x):
        current = self.head
        while current is not None:
            if current.value == x:
                return current
            current = current.next
        return 
        
    def delete(self, x):
        if self.head is None:
            return 
        if self.head.value == x:
            self.head = self.head.next
            return
        
        current = self.head
        while current is not None:
            if current.next is None:
                return 
            elif current.next.value == x:
                tmp = current.next
                current.next = tmp.next
                return 
            current = current.next
            

    def __len__(self):
        count = 0
        current = self.head
        while current is not None:
            count += 1
            current = current.next            
        return count
        