# 1. implementations/sorted_array_dict.py
# A dictionary built on a sorted Python list.

# search(x): binary search, returns True or False
# insert(x): keeps the list sorted
# delete(x)
# min(), max()
# successor(x): the next bigger value after x, or None
# Big O comment above each method. Check they match the book's table

class dictionary():
    def __init__(self):
        self.dic = []

    def search(self, x):
        left = 0 # left most index
        right = len(self.dic) - 1 # right most index


        while left <= right:
            middle = (left + right) // 2 
            if self.dic[middle] == x:
                return True
            if x < self.dic[middle]:
                right = middle - 1
            else:
                left = middle + 1
        return False


    def insert(self, x):
        if len(self.dic) == 0:
            self.dic.append(x)
            return

        left = 0
        right = len(self.dic) - 1
        while left <= right:
            middle = (left + right) // 2
            if self.dic[middle] < x:
                left = middle + 1
            else:
                right = middle - 1

        self.dic.insert(left, x)

    def delete(self, x):
        self.dic.remove(x)

    def min(self):
        if len(self.dic) == 0:
            raise IndexError("Dictionary is empty")
        return self.dic[0]

    def max(self):
        if len(self.dic) == 0:
            raise IndexError("Dictionary is empty")
        return self.dic[-1]

    def successor(self, x):
        # if len(self.dic) == 0:
        #     raise IndexError("Dictionary is empty")
        # find_x_index = None
        # for i in range(len(self.dic)):
        #     if self.dic[i] == x:
        #         find_x_index = i
        # if find_x_index == None:
        #     raise ValueError("Value not found.")
        # if find_x_index == (len(self.dic) - 1):
        #     return None
        # else:
        #     return self.dic[find_x_index + 1]

        if self.dic.index(x) == (len(self.dic) - 1):
            return None
        else:
            return self.dic[self.dic.index(x) + 1]