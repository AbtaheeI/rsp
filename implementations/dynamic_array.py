# 1. dynamic_array.py
# A DynamicArray class that doesn't use Python's list growing for you. Store items in a fixed-size list made with [None] * capacity, and handle growing yourself.

# append(x): doubles the capacity when full
# get(i) and set(i, x): raise IndexError if i is out of range
# pop(): removes and returns the last item
# __len__
# Keep a copieser of how many items get copied during resizes. Append 1,000 items and check the copieser is under 2,000. That's 2.6's geometric series, proven by your own code.




class DynamicArray():
    def __init__(self, capacity = 1):
        self.ls = [None] * capacity
        self.copies = 0
        self.index = 0

    def append(self, x):
        if len(self.ls) == 0:
            new_ls = [None] * 1
            self.ls = new_ls
        elif self.index == len(self.ls): 
            new_ls = [None] * (len(self.ls) * 2)
            for index, value in enumerate(self.ls):
                new_ls[index] = value
                self.copies += 1
            self.ls = new_ls
        self.ls[self.index] = x
        self.index += 1
        return

    def get(self, i):
        if i >= self.index or i < 0:
            raise IndexError("i is out of range")
        return self.ls[i]

    def set(self, i, x):
        if i >= self.index or i < 0:
            raise IndexError("i is out of range")        
        self.ls[i] = x
        return

    def pop(self):
        if self.index == 0:
            raise IndexError("List is empty")
        tmp = self.ls[self.index - 1] 
        self.ls[self.index - 1] = None
        self.index -= 1
        return tmp

    def __len__(self):
        return self.index

if __name__ == "__main__":
    test = DynamicArray()
    for i in range(1000):
        test.append(i)
    assert test.copies == 1023
    assert len(test) == 1000
    assert test.get(999) == 999
    print("all tests passed")