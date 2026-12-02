# 3. stack.py
# Two versions with the same methods: ArrayStack built on a Python list, and LinkedStack built on nodes.

# push(x), pop(), peek(), is_empty(), __len__
# pop() and peek() raise IndexError when empty
# Write the Big O of each method in a comment above it

class ArrayStack():
    def __init__(self):
        self.ls = []

    def push(self, x):
        self.ls.append(x)

    def pop(self):
        if len(self.ls) == 0:
            raise IndexError("Stack is empty")
        return self.ls.pop()

    def peek(self):
        if len(self.ls) == 0:
            raise IndexError("Stack is empty")
        return self.ls[-1]

    def is_empty(self):
        return len(self.ls) == 0

    def __len__(self):
        return len(self.ls)

class Node():
    def __init__(self, value, next = None):
        self.value = value
        self.next = next    


class LinkedStack():
    def __init__(self):
        self.head = None

    def push(self, x):        
        tmp = self.head
        self.head = Node(x, tmp)
        return

    def pop(self):
        if self.head is None:
            raise IndexError("Stack is empty")
        tmp = self.head
        self.head = self.head.next
        return tmp.value

    def peek(self):
        if self.head is None:
            raise IndexError("Stack is empty")
        return self.head.value

    def is_empty(self):
        return self.head is None

    def __len__(self):
        count = 0
        current = self.head
        while current is not None:
            count += 1
            current = current.next
        return count