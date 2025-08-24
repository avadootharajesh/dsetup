from collections import deque as dq
from collections import defaultdict as dd

def levelorder(root):
    if not root: return []
    queue = dq([root])
    result = []
    while queue:
        level = []
        for i in range(len(queue)):
            node = queue.popleft()
            level.append(node.data)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        result.append(level)
    return result

def levelorder2(root):
    if not root: return []
    queue = dq([root])
    result = []
    while queue:
        curr = queue.popleft()
        result.append(curr.data)
        if curr.left: queue.append(curr.left)
        if curr.right: queue.append(curr.right)
    return result

def reverselevelorder(root):
    if not root: return []
    queue = dq([root])
    result = []
    while queue:
        level = []
        for i in range(len(queue)):
            node = queue.popleft()
            level.append(node.data)
            if node.right: queue.append(node.right)
            if node.left: queue.append(node.left)
        result.append(level)
    return result

def frombottomlevelorder(root):
    if not root: return []
    queue = dq([root])
    result = []
    while queue:
        curr = queue.pop()
        result.append(curr.data)
        if curr.left: queue.append(curr.left)
        if curr.right: queue.append(curr.right)
    return result[::-1]