# BST Traversals

# Inorder traversal
def inorderTraversal(root):
    if root:
        inorderTraversal(root.left)
        print(root.data)
        inorderTraversal(root.right)
        
# Preorder traversal
def preorderTraversal(root):
    if root:    
        print(root.data)
        preorderTraversal(root.left)
        preorderTraversal(root.right)
        
# Postorder traversal
def postorderTraversal(root):
    if root:
        postorderTraversal(root.left)
        postorderTraversal(root.right)
        print(root.data)
        
# Levelorder traversal
def levelorderTraversal(root):
    if not root: return []
    result = []
    queue = [root]
    while queue:
        currentlevel = []
        levelsize = len(queue)
        for _ in range(levelsize):
            node = queue.pop(0)
            currentlevel.append(node.data)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        result.append(currentlevel)
    return result

# Zigzag traversal
def zigzagTraversal(root):
    if not root: return []
    result = []
    queue = [root]
    leftToRight = True
    while queue:
        levelsize = len(queue)
        currentlevel = []
        for _ in range(levelsize):
            node = queue.pop(0)
            
            if leftToRight: currentlevel.append(node.data)
            else: currentlevel.insert(0, node.data)
            
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
            
        result.append(currentlevel)
        leftToRight = not leftToRight
        
    return result

# Vertical traversal
from collections import defaultdict as dd
def verticalTraversal(root):
    if not root: return []
    columntable = dd(list)
    queue = [(root, 0)]
    while queue:
        node, column = queue.pop(0)
        if node:
            columntable[column].append(node.data)
            queue.append((node.left, column - 1))
            queue.append((node.right, column + 1))
    result = []
    sortedcolumns = sorted(columntable.keys())
    for i in sortedcolumns: result.append(columntable[i])
    return result

# Diagonal traversal
def diagonalTraversal(root):
    if not root: return []
    diagonalmap = dd(list)
    queue = [(root, 0)]
    while queue:
        node, diagonal = queue.pop(0)
        if node:
            diagonalmap[diagonal].append(node.data)
            queue.append((node.left, diagonal + 1))
            queue.append((node.right, diagonal))
    result = []
    sorteddiagonals = sorted(diagonalmap.keys())
    for i in sorteddiagonals: result.append(diagonalmap[i])
    return result

# Boundary traversal
def isleaf(node):
    return not node.left and not node.right
def getleftboundary(root):
    boundary = []
    while root:
        if not isleaf(root): boundary.append(root.data)
        root = root.left if root.left else root.right
    return boundary
def getrightboundary(root):
    stack = []
    boundary = []
    while root:
        if not isleaf(root): stack.append(root.data)
        root = root.right if root.right else root.left
    return stack
def getleafnodes(root):
    if isleaf(root): return [root.data]
    if not root: return []
    return getleafnodes(root.left) + getleafnodes(root.right)
def boundaryTraversal(root):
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
