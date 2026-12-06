# 2. implementations/bst_basic.py
# A TreeNode class (value, left, right) and a BST class with:

# insert(x)
# search(x): returns the node or None
# min() and max()

class TreeNode():
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BST():
    def __init__(self):
        self.root = None

    def insert(self, x):
        if self.root is None:
            self.root = TreeNode(x)
            return

        current = self.root
        while True:
            if x == current.value:
                return
            elif x > current.value:
                if current.right is None:
                    current.right = TreeNode(x)
                    return
                current = current.right

            else: 
                if current.left is None:
                    current.left = TreeNode(x)
                    return
                current = current.left

    def search(self, x):
        current = self.root
        while current is not None:
            if x == current.value:
                return current
            elif x > current.value:
                current = current.right
            else:
                current = current.left 
        return

    def min(self):
        if self.root is None:
            raise IndexError("Tree is empty")
        current = self.root
        while current.left is not None:
            current = current.left
        return current

    def max(self):
        if self.root is None:
            raise IndexError("Tree is empty")
        current = self.root
        while current.right is not None:
            current = current.right
        return current
    
            