# Class 1: TreeNode
# Attribute	Starts as
# value	the value passed in
# left	None
# right	None
# Class 2: BST

# It has one attribute, root, which starts as None.

# #	Method	What it does	If empty	Cost
# 1	insert(x)	Add x in the right spot. If x is already there, do nothing	x becomes the root	O(h)
# 2	search(x)	Return the node holding x, or None if it's not there	return None	O(h)
# 3	min()	Return the smallest value	raise IndexError	O(h)
# 4	max()	Return the largest value	raise IndexError	O(h)
# 5	in_order()	Return a Python list of values: left, node, right	return []	O(n)
# 6	pre_order()	Return a Python list of values: node, left, right	return []	O(n)
# 7	post_order()	Return a Python list of values: left, right, node	return []	O(n)
# 8	height()	Return the number of edges on the longest path from root to leaf	return -1	O(n)
# 9	delete(x)	Remove x and keep the tree a valid BST	raise ValueError	O(h)

# Your old min and max returned the node. These return the value.

# Rules
# Use recursion for 5 to 8. The rest can be loops or recursion, your choice.
# delete also raises ValueError if x isn't in a non-empty tree.
# delete must handle a leaf, one child and two children, and any of those could be the root.

class TreeNode:
    def __init__(self, value, left = None, right = None):
        self.value = value
        self.left = left
        self.right = right

class BST:
    def __init__(self):
        self.root = None

    def insert(self, x):
        if self.root is None:
            self.root = TreeNode(x)

        current = self.root
        while current is not None:
            if current.value == x:
                return
            elif current.value < x:
                if current.right is None:
                    current.right = TreeNode(x)
                current = current.right
            else:
                if current.left is None:
                    current.left = TreeNode(x)                
                current = current.left

    def search(self, x):
        current = self.root
        while current is not None:
            if current.value == x:
                break
            elif current.value > x:
                current = current.left
            else:
                current = current.right
        return current

    def min(self):
        if self.root is None:
            raise IndexError("BST is empty")

        current = self.root
        while current.left is not None:
            current = current.left
        return current.value

    def max(self):
        if self.root is None:
            raise IndexError("BST is empty")

        current = self.root
        while current.right is not None:
            current = current.right
        return current.value  
        
# 5	in_order()	Return a Python list of values: left, node, right	return []	O(n)
    def in_order(self):
        ls = []

        if self.root is None:
            return ls.append(self.root)

        return self.in_order(self.root.left) + self.in_order(self.root) + self.in_order(self.root.right)

        
        