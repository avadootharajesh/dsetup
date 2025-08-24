# Top view

from collections import deque as dq, defaultdict as dd
def topView(root):
    if not root: return []
    topnodes = {}
    queue = dq([(root, 0)])
    while queue:
        node, hd = queue.popleft()
        if hd not in topnodes: topnodes[hd] = node.data
        if node.left: queue.append((node.left, hd - 1))
        if node.right: queue.append((node.right, hd + 1))
    return [topnodes[key] for key in sorted(topnodes.keys())]

def leftView(root):
    if not root: return []
    leftnodes = []
    queue = dq([(root, 0)])
    maxlevelseen = -1
    while queue:
        node, level = queue.popleft()
        if level > maxlevelseen:
            leftnodes.append(node.data)
            maxlevelseen = level
        if node.left: queue.append((node.left, level + 1))
        if node.right: queue.append((node.right, level + 1))
    return leftnodes

def bottomView(root):
    if not root: return []
    bottomnodes = {}
    queue = dq([(root, 0)])
    while queue:
        node, hd = queue.popleft()
        bottomnodes[hd] = node.data
        if node.left: queue.append((node.left, hd - 1))
        if node.right: queue.append((node.right, hd + 1))
    return [bottomnodes[key] for key in sorted(bottomnodes.keys())]

def rightView(root):
    if not root: return []
    rightnodes = []
    queue = dq([(root, 0)])
    maxlevelseen = -1
    while queue:
        node, level = queue.popleft()
        if level > maxlevelseen:
            rightnodes.append(node.data)
            maxlevelseen = level
        if node.right: queue.append((node.right, level + 1))
        if node.left: queue.append((node.left, level + 1))
    return rightnodes