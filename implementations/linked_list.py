# File: implementations/linked_list.py in your rsp repo

# Build: a singly linked list class LinkedList that keeps head, tail and a size count.

# Method	Behaviour	Target cost
# push_front(val)	add to the front	O(1)
# push_back(val)	add to the back	O(1)
# pop_front()	remove the first node and return its value; raise IndexError if empty	O(1)
# find(val)	return True if val is in the list, else False	O(n)
# delete(val)	remove the first node holding val; raise ValueError if it's not there	O(n)
# reverse()	reverse the list in place, with no new nodes and no Python list	O(n) time, O(1) extra space
# __len__	number of nodes	O(1)
# __iter__	yield the values front to back	
# __repr__	e.g. LinkedList([5, 9, 2])	


class Node:
    def __init__(self, value, next = None):
        self.value = value
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def push_front(self, val):
        if self.size == 0:
            self.head = Node(val)
            self.tail = self.head
            self.size += 1
            return

        tmp = self.head
        self.head = Node(val, tmp)
        self.size += 1
        return

    def push_back(self, val):
        if self.size == 0:
            self.head = Node(val)
            self.tail = self.head
            self.size += 1
            return

        self.tail.next = Node(val)
        self.tail = self.tail.next
        self.size += 1
        return

    def pop_front(self):
        if self.size == 0:
            raise IndexError("Linked List is empty")

        tmp = self.head
        self.head = tmp.next
        if self.size == 1:
            self.tail = None
        self.size -= 1
        return tmp.value

    def find(self, val):
        current = self.head
        while current is not None:
            if current.value == val:
                return True
            current = current.next
        return False

    def delete(self, val):
        if self.size == 0:
            raise ValueError("Value not in list")

        if self.head.value == val:
            self.head = self.head.next
            if self.size == 1:
                self.tail = None
            self.size -= 1
            return
        

        current = self.head
        while current.next is not None:
            if current.next.value == val:
                if current.next.next is not None:
                    current.next = current.next.next
                    self.size -= 1
                    return
                else:
                    self.tail = current
                    current.next = None
                    self.size -= 1
                    return
            current = current.next
        
        raise ValueError("Value not in list")

    def reverse(self):
        prev = None
        current = self.head
        while current is not None:
            tmp = current    
            current = current.next
            if current is None:
                self.head = tmp  
            tmp.next = prev
            if prev is None:
                self.tail = tmp
            prev = tmp

    def __len__(self):
        return self.size

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.value
            current = current.next

    def __repr__(self):
        ls = []
        current = self.head
        while current is not None:
            ls.append(current.value)
            current = current.next
        return f"LinkedList({ls})"
 # __repr__	e.g. LinkedList([5, 9, 2])	       

    
        
        