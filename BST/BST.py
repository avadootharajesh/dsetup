# BST Implementation

class Node:
    def __init__(self, data, left = None, right = None):
        self.data = data
        self.left = left
        self.right = right

    def __str__(self):
        return str(self.data)

class BST:
    def __init__(self):
        self.root = None

    def insert(self, data):
        self.root = self._insert(data, self.root)

    def _insert(self, data, node):
        if node is None: node = Node(data)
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
        while node.left is not None: node = node.left
        return node.data
    
    def depth(self):
        return self._depth(self.root)

    def _depth(self, node):
        if node is None: return 0
        else: return max(self._depth(node.left), self._depth(node.right)) + 1
        
    def height(self):
        return self._height(self.root)

    def _height(self, node):
        if node is None: return -1
        else: return max(self._height(node.left), self._height(node.right)) + 1
        
    def diameter(self):
        diam = [0]
        self._diameter(self.root, diam)
        return diam[0]

    def _diameter(self, node, diam):
        if node is None: return 0
        left = self._diameter(node.left)
        right = self._diameter(node.right)
        diam[0] = max(diam[0], left + right + 1)
        return max(left, right) + 1
    
    def level(self, data):
        return self._level(data, self.root)

    def _level(self, data):
        if not self.search(data): return -1
        if not self.root: return -1
        queue = [(self.root, 0)]
        while queue:
            node, level = queue.pop(0)
            if node.data == data: return level
            if node.left: queue.append((node.left, level + 1))
            if node.right: queue.append((node.right, level + 1))
        return -1
    
    def getmin(self):
        if not self.root: return None
        return self._getmin(self.root)
    
    def _getmin(self, node):
        if node.left: return self._getmin(node.left)
        return node.data
    
    def getmax(self):
        if not self.root: return None
        return self._getmax(self.root)
    
    def _getmax(self, node):
        if node.right: return self._getmax(node.right)
        return node.data
    
    def lowestcommonancestor(self, data1, data2):
        return self._lowestcommonancestor(data1, data2, self.root)
    
    def _lowestcommonancestor(self, data1, data2, node):
        if node is None: return None
        if data1 < node.data and data2 < node.data: return self._lowestcommonancestor(data1, data2, node.left)
        if data1 > node.data and data2 > node.data: return self._lowestcommonancestor(data1, data2, node.right)
        return node
    
    def isleaf(self, node):
        return not node.left and not node.right
    
    def isbst(self):
        return self._isbst(self.root)
    
    def _isbst(self, node, minval = float('-inf'), maxval = float('inf')):
        if node is None: return True
        if not minval < node.data < maxval: return False
        return self._isbst(node.left, minval, node.data) and self._isbst(node.right, node.data, maxval)
    
    def countnodes(self):
        return self._countnodes(self.root)
    
    def _countnodes(self, node):
        if node is None: return 0
        return 1 + self._countnodes(node.left) + self._countnodes(node.right)
    
    def isbalanced(self):
        return self._isbalanced(self.root)
    
    def _isbalanced(self, node):
        if node is None: return True
        left = self._depth(node.left)
        right = self._depth(node.right)
        if abs(left - right) > 1: return False
        return self._isbalanced(node.left) and self._isbalanced(node.right)
    
    def kthsmallest(self, k):
        return self._kthsmallest(k, self.root)
    
    def _kthsmallest(self, k, node):
        stack = []
        curr = node
        cnt = 0
        while stack or curr:
            while curr:
                stack.append(curr)
                curr = curr.left
            curr = stack.pop()
            cnt += 1
            if cnt == k: return curr.data
            curr = curr.right
        return None
    
    def isidentical(self, root1, root2):
        return self._isidentical(root1, root2)
    
    def _isidentical(self, root1, root2):
        if root1 is None and root2 is None: return True
        if root1 is None or root2 is None: return False
        return root1.data == root2.data and self._isidentical(root1.left, root2.left) and self._isidentical(root1.right, root2.right)
    
    def sortedarraytobst(self, arr):
        return self._sortedarraytobst(arr, 0, len(arr) - 1)
    
    def _sortedarraytobst(self, arr, start, end):
        if start > end: return None
        mid = (start + end) // 2
        node = Node(arr[mid])
        node.left = self._sortedarraytobst(arr, start, mid - 1)
        node.right = self._sortedarraytobst(arr, mid + 1, end)
        return node
    
    def levelordertobst(self, arr):
        return self._levelordertobst(arr)
    
    def _levelordertobst(self, arr):
        root = None
        for i in arr: root = self._insert(i, root)
        return root
    
    def rangesum(self, low, high):
        return self._rangesum(low, high, self.root)
    
    def _rangesum(self, low, high, node):
        if node is None: return 0
        if node.data < low: return self._rangesum(low, high, node.right)
        elif node.data > high: return self._rangesum(low, high, node.left)
        else: return node.data + self._rangesum(low, high, node.left) + self._rangesum(low, high, node.right)
        
    def issubtree(self, root1, root2):
        return self._issubtree(root1, root2)
    
    def _issubtree(self, root1, root2):
        if root1 is None: return False
        if root2 is None: return True
        if self.isidentical(root1, root2): return True
        return self._issubtree(root1.left, root2) or self._issubtree(root1.right, root2)
    
    def mirror(self):
        return self._mirror(self.root)
    
    def _mirror(self, node):
        if node is None: return None
        node.left, node.right = node.right, node.left
        self._mirror(node.left)
        self._mirror(node.right)
        return node
    
    def leafnodecount(self):
        return self._leafnodecount(self.root)
    
    def _leafnodecount(self, node):
        if node is None: return 0
        if node.left is None and node.right is None: return 1
        return self._leafnodecount(node.left) + self._leafnodecount(node.right)
    
    def leafnodes(self):
        return self._leafnodes(self.root)
    
    def _leafnodes(self, node):
        if node is None: return []
        if node.left is None and node.right is None: return [node.data]
        return self._leafnodes(node.left) + self._leafnodes(node.right)
    
    def flattenbsttolinkedlist(self):
        return self._flattenbsttolinkedlist(self.root)
    
    def _flattenbsttolinkedlist(self, node):
        def flattenhelper(node):
            nonlocal prev
            if node is None: return
            flattenhelper(node.left)
            if prev is not None: prev.right = node
            prev = node
            flattenhelper(node.right)
        prev = None
        flattenhelper(node)
        return prev
    
    def __str__(self):
        return str(self.root)

    def __repr__(self):
        return str(self)

    def __iter__(self):
        return BSTIterator(self.root)

class BSTIterator:
    def __init__(self, root):
        self.stack = []
        self._pushall(root)

    def _pushall(self, node):
        while node is not None:
            self.stack.append(node)
            node = node.left

    def __next__(self):
        if self.stack:
            node = self.stack.pop()
            self._pushall(node.right)
            return node
        raise StopIteration()

    def __iter__(self):
        return self