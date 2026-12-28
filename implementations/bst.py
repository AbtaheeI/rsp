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
        
    def in_order(self):
        ls = []
        self._in_order(self.root, ls)
        return ls

    def _in_order(self, node: TreeNode, ls: list):
        if node is None:
            return 
        self._in_order(node.left, ls)
        ls.append(node.value)
        self._in_order(node.right, ls)

    def pre_order(self):
        ls = []
        self._pre_order(self.root, ls)
        return ls        

    def _pre_order(self, node: TreeNode, ls: list):
        if node is None:
            return 
        ls.append(node.value)
        self._pre_order(node.left, ls)
        self._pre_order(node.right, ls)    

    def post_order(self):
        ls = []
        self._post_order(self.root, ls)
        return ls        

    def _post_order(self, node: TreeNode, ls: list):
        if node is None:
            return 
        self._post_order(node.left, ls)
        self._post_order(node.right, ls)
        ls.append(node.value)   

    def height(self):
        return self._height(self.root)

    def _height(self, node):
        current_height = -1
        if node is None:
            return current_height
        left_height = self._height(node.left)
        right_height = self._height(node.right)
        if left_height > current_height:
            current_height = left_height
        if right_height > current_height:
            current_height = right_height
        current_height += 1
        return current_height

    # 9	delete(x)	Remove x and keep the tree a valid BST	raise ValueError	O(h)
    def delete(self, x):
        current = self.root
        previous_node = None
        while current is not None:
            if current.value == x:
                break
            elif current.value > x:
                previous_node = current
                current = current.left
            else:
                previous_node = current
                current = current.right 

        if current is None:
            raise ValueError

        # case 1: when deleting root and no values
        if previous_node is None and current.left is None and current.right is None:
            self.root = None
            return
            
        # case 2: when deletion has no children
        if current.left is None and current.right is None:
            if current.value > previous_node.value:
                previous_node.right = None
            else:
                previous_node.left = None
            return

        # case 3: when there is one child, current is root and there is no previous node
        if previous_node is None and current.left is not None and current.right is None:
            self.root = current.left
            return

        if previous_node is None and current.left is None and current.right is not None:
            self.root = current.right
            return

        # case 4: when there is one child but it isnt root
        if previous_node.left == current and current.left is not None and current.right is None:
            previous_node.left = current.left
            return

        if previous_node.left == current and current.left is None and current.right is not None:
            previous_node.left = current.right
            return

        if previous_node.right == current and current.left is not None and current.right is None:
            previous_node.right = current.left
            return

        if previous_node.right == current and current.left is None and current.right is not None:
            previous_node.right = current.right
            return

        # case 5: when there is two children and not root
        if current.left is not None and current.right is not None:
            tmp = current
            prev = tmp
            tmp = tmp.right
            while tmp.left is not None:
                prev = tmp
                tmp = tmp.left
            current.value = tmp.value

            
            if prev.right == tmp:
                prev.right = tmp.right
                return
            prev.left = tmp.right
            return