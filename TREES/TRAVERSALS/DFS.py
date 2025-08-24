from collections import defaultdict as dd
from collections import deque as dq

def inorder(root):
    if root:
        inorder(root.left)
        print(root.data)
        inorder(root.right)
        
def preorder(root):
    if root:
        print(root.data)
        preorder(root.left)
        preorder(root.right)
        
def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data)
        
def verticalorder(root):
    if not root: return []
    verticalmap = dd(list)
    queue = dq([(root, 0)])
    while queue:
        node, hd = queue.popleft()
        verticalmap[hd].append(node.data)
        if node.left: queue.append((node.left, hd - 1))
        if node.right: queue.append((node.right, hd + 1))
    return [verticalmap[key] for key in sorted(verticalmap.keys())] # now flatten this

# by strivers
def verticalorder2(root):
    if not root: return []
    verticalmap = dd(dd(list))
    queue = dq([(root, 0, 0)])
    while queue:
        node, hd, level = queue.popleft()
        verticalmap[hd][level].append(node.data)
        if node.left: queue.append((node.left, hd - 1, level + 1))
        if node.right: queue.append((node.right, hd + 1, level + 1))
    result = []
    for hd in sorted(verticalmap.keys()):
        for level in sorted(verticalmap[hd].keys()):
            result.append(verticalmap[hd][level])
    return result

# ----------------------------------------------------------------------------------------------------- #

from collections import defaultdict as dd
from collections import deque as dq

def iterativepreorder(root):
    if not root: return []
    stack = [root]
    result = []
    while stack:
        node = stack.pop()
        result.append(node.data)
        if node.right: stack.append(node.right)
        if node.left: stack.append(node.left)
    return result

def iterativeinorder(root):
    if not root: return []
    stack = []
    result = []
    while stack or root:
        while root:
            stack.append(root)
            root = root.left
        root = stack.pop()
        result.append(root.data)
        root = root.right
    return result


def iterativepostorder(root):
    if not root: return []
    stack = [root]
    result = []
    while stack:
        node = stack.pop()
        result.append(node.data)
        if node.right: stack.append(node.right)
        if node.left: stack.append(node.left)
    return result[::-1]


# ----------------------------------------------------------------------------------------------------- #


def allinone(root):
    if not root: return []
    pre = []
    ino = []
    post = []
    stack = [(root, 1)]
    while stack:
        node, hd = stack.pop()
        if hd == 1:
            pre.append(node.data)
            stack.append((node, 2))
            if node.left: stack.append((node.left, 1))
        elif hd == 2:
            ino.append(node.data)
            stack.append((node, 3))
            if node.right: stack.append((node.right, 1))
        else:
            post.append(node.data)
            
    return pre, ino, post