# Part 3: The task

# File: implementations/heap.py

# Build: a class MinHeap that stores its values in one Python list, starting empty.

# Method	What it does	If empty	Cost
# push(x)	add x	works normally	O(log n)
# peek()	return the smallest, without removing it	raise IndexError	O(1)
# pop()	remove and return the smallest	raise IndexError	O(log n)
# heapify(ls)	replace the heap's contents with the values in ls, as a valid heap	gives an empty heap	O(n)
# __len__	number of values	0	O(1)
# _sift_up(i)	move the item at index i up to its place		O(log n)
# _sift_down(i)	move the item at index i down to its place		O(log n)

# Rules:

# Don't use Python's heapq
# Duplicates are allowed
# heapify shouldn't change the list you pass in

class MinHeap:
    def __init__(self):
        self.ls = []

    def _sift_up(self, i):
        while self.ls[i] < self.ls[(i - 1)//2] and i > 0:
            self.ls[i], self.ls[(i - 1)//2] = self.ls[(i - 1)//2], self.ls[i]
            i = (i-1)//2

    def push(self, x):
        self.ls.append(x)
        self._sift_up(len(self.ls) - 1)

    def peek(self):
        if len(self.ls) == 0:
            raise IndexError("List is empty")
        return self.ls[0]

    def __len__(self):
        return len(self.ls)

    def _sift_down(self, i):
        while 2*i+1 < len(self.ls):
            smaller_child = 2*i+1
            if (2*i+2 < len(self.ls)) and (self.ls[2*i+1] > self.ls[2*i+2]):
                  smaller_child = 2*i+2

            if self.ls[i] > self.ls[smaller_child]:
                self.ls[i], self.ls[smaller_child] = self.ls[smaller_child], self.ls[i]
                i = smaller_child
            else:
                break

    def pop(self):
        if len(self.ls) == 0:
            raise IndexError("List is empty")

        self.ls[0], self.ls[len(self.ls) - 1] = self.ls[len(self.ls) - 1], self.ls[0]
        tmp = self.ls.pop()
        self._sift_down(0)        
        return tmp 

    def heapify(self, nums: list):
        self.ls.clear()
        for i in nums:
            self.ls.append(i)
        i = len(self.ls) - 1
        while i > - 1:
            if 2*i+1 < len(self.ls):
                self._sift_down(i)
            i -= 1
        