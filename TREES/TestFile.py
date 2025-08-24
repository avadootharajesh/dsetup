from collections import deque as dq
from collections import defaultdict as dd

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def __str__(self):
        return str(self.data)

class BST:
    def __init__(self):
        self.root = None

    def __str__(self):
        return str(self.root)
    
    def insert(self, data):
        self.root = self._insert(data, self.root)

    def _insert(self, data, node):
        if node is None: return Node(data)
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
        if node.left is None: return node.data
        else: return self._min(node.left)
        
    def _max(self, node):
        if node.right is None: return node.data
        else: return self._max(node.right)
        
    def construct(self, arr):
        for i in range(len(arr)):
            self.insert(arr[i])
        return self.root
    
    def verticalOrder(self):
        if self.root is None: return []
        q = dq([(self.root, 0)])
        verticalmap = dd(list)
        while q:
            node, hd = q.popleft()
            verticalmap[hd].append(node.data)
            if node.left: q.append((node.left, hd - 1))
            if node.right: q.append((node.right, hd + 1))
        return [verticalmap[key] for key in sorted(verticalmap.keys())]
    
    # wrong solution for vertical order by strivers
    def verticalOrder2(self):
        if self.root is None: return []
        q = dq([(self.root, 0, 0)])
        verticalmap = dd(lambda: dd(list))
        while q:
            node, hd, level = q.popleft()
            verticalmap[hd][level].append(node.data)
            if node.left: q.append((node.left, hd - 1, level + 1))
            if node.right: q.append((node.right, hd + 1, level + 1))
        result = []
        for hd in sorted(verticalmap.keys()):
            for level in sorted(verticalmap[hd].keys()):
                result.append(verticalmap[hd][level])
        return result
    
    def pathtonode(self, node):
        if self.root is None: return []
        arr = []
        res = self._findpath(node, self.root, arr)
        if res : return arr
        else: return []
    
    def _findpath(self, node, root, arr):
        if root is None: return False
        arr.append(root.data)
        if root.data == node: return True
        if self._findpath(node, root.left, arr) or self._findpath(node, root.right, arr): return True
        arr.pop()
        return False

def test():
    tree = BST()
    tree.construct([5, 3, 7, 2, 4, 6, 8, 3.5])
    path = tree.pathtonode(3.5)
    if path: print(path)
    else: print("Path not found")

test()