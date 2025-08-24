class BST:
    
    class Node:
        def __init__(self, data, left = None, right = None):
            self.data = data
            self.left = left
            self.right = right
        def __str__(self):
            return str(self.data)
        def __repr__(self):
            return str(self.data)
    
    def __init__(self):
        self.root = None
        
    def insert(self, data):
        self.root = self._insert(data, self.root)
        
    def _insert(self, data, node):
        if node is None: return self.Node(data)
        elif data <= node.data: node.left = self._insert(data, node.left)
        else: node.right = self._insert(data, node.right)
        return node
        
    def search(self, data):
        return self._search(data, self.root)
        
    def _search(self, data, node):
        if node is None: return False
        elif data < node.data: return self._search(data, node.left)
        elif data > node.data: return self._search(data, node.right)
        else: return True
        
    def delete(self, data):
        self.root = self._delete(data, self.root)
        
    def _delete(self, data, node):
        if node is None: return None
        elif data < node.data: node.left = self._delete(data, node.left)
        elif data > node.data: node.right = self._delete(data, node.right)
        else:
            if node.left is None: return node.right
            elif node.right is None: return node.left
            else:
                node.data = self._min(node.right)
                node.right = self._delete(node.data, node.right)
        return node
        
    def _min(self, node):
        while node.left: node = node.left
        return node.data
        
    def level(self, data):
        if not self.search(data): return -1
        if not self.root: return -1
        queue = [(self.root, 0)]
        while queue:
            node, level = queue.pop(0)
            if node.data == data: return level
            if node.left: queue.append((node.left, level + 1))
            if node.right: queue.append((node.right, level + 1))
        return -1
    
    def maxnode(self):
        if not self.root: return None
        node = self.root
        while node.right is not None: node = node.right
        return node
        
    def minnode(self):
        if not self.root: return None
        node = self.root
        while node.left is not None: node = node.left
        return node
    
    def maxdepth(self):
        return self._maxdepth(self.root)
        
    def _maxdepth(self, node):
        if node is None: return 0
        return 1 + max(self._maxdepth(node.left), self._maxdepth(node.right))
    
    def height(self):
        return self._height(self.root)
        
    def _height(self, node):
        if node is None: return -1
        return max(self._height(node.left), self._height(node.right)) + 1
    
    def isbalanced(self):
        return self._isbalanced(self.root)
        
    def _isbalanced(self, node):
        if node is None: return True
        left = self._height(node.left)
        right = self._height(node.right)
        if abs(left - right) > 1: return False
        return self._isbalanced(node.left) and self._isbalanced(node.right)
    
    def isbalancedOptimal(self):
        return self._isbalancedOptimal(self.root)
    
    def heightforBalance(self, node):
        if node is None: return 0
        leftheight = self.heightforBalance(node.left)
        if leftheight == -1: return -1
        rightheight = self.heightforBalance(node.right)
        if rightheight == -1: return -1
        if abs(leftheight - rightheight) > 1: return -1
        return 1 + max(leftheight, rightheight)
        
    def _isbalancedOptimal(self, node):
        return self.heightforBalance(node) != -1
    
    def isbst(self):
        return self._isbst(self.root)
        
    def _isbst(self, node, minval = float('-inf'), maxval = float('inf')):
        if node is None: return True
        if not minval < node.data < maxval: return False
        return self._isbst(node.left, minval, node.data) and self._isbst(node.right, node.data, maxval) 
    
    
    
class BSTIterator:
    def __init__(self, root, isrev):
        self.stack = []
        self.reverse = isrev
        self._pushall(root)
    
    def _pushall(self, node):
        while node is not None:
            self.stack.append(node)
            if self.reverse: node = node.right
            else: node = node.left
    
    def hasnext(self):
        return bool(self.stack)
    
    def next(self):
        node = self.stack.pop()
        if not self.reverse: self._pushall(node.right)
        else: self._pushall(node.left)
        return node.val
    
def twosum(root, target):
    i = BSTIterator(root, False)
    j = BSTIterator(root, True)
    while i<j:
        sum = i.next() + j.next()
        if sum == target: return True
        elif sum < target: i.next()
        else: j.next()
    return False


def constructBTFromArray(arr, n):
    if n==0: return None
    nodes = [BST.Node(arr[i]) for i in range(n)]
    for i in range(n):
        lc = 2*i + 1
        rc = 2*i + 2
        if lc<n: nodes[i].left = nodes[lc]
        if rc<n: nodes[i].right = nodes[rc]
    return nodes[0]