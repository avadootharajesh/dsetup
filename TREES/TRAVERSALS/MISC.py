from collections import deque as dq
from collections import defaultdict as dd

def zigzaglevelorder(root):
    if not root: return []
    queue = dq([root])
    result = []
    ltor = True
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.data)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        if ltor: result.append(level)
        else: result.append(level[::-1])
        ltor = not ltor
    return result


def boundarytraversal(root):
    def isleaf(node):
        return not node.left and not node.right
    
    def getleafnodes(root):
        if isleaf(root): return [root.data]
        if not root: return []
        return getleafnodes(root.left) + getleafnodes(root.right)
    
    def getrightboundary(root):
        stack = []
        boundary = []
        while root:
            if not isleaf(root): stack.append(root.data)
            root = root.right if root.right else root.left
        return stack[::-1]
    
    def getleftboundary(root):
        boundary = []
        while root:
            if not isleaf(root): boundary.append(root.data)
            root = root.left if root.left else root.right
        return boundary
    
    if not root: return []
    boundary = []
    if not isleaf(root): boundary.append(root.data)
    leftboundary = getleftboundary(root)
    if leftboundary: boundary.extend(leftboundary)
    leafnodes = getleafnodes(root)
    if leafnodes: boundary.extend(leafnodes)
    rightboundary = getrightboundary(root)
    if rightboundary: boundary.extend(rightboundary[::-1])
    return boundary


def diagonaltraversal(root):
    if not root: return []
    diagonalmap = dd(list)
    queue = [(root, 0)]
    while queue:
        curr, diag = queue.pop(0)
        diagonalmap[diag].append(curr.data)
        if curr.left: queue.append((curr.left, diag + 1))
        if curr.right: queue.append((curr.right, diag))
    return [diagonalmap[key] for key in sorted(diagonalmap.keys())] # now flatten this

