from collections import deque as dq
from collections import defaultdict as dd
from collections import OrderedDict as od

def topview(root):
    if not root: return []
    topmap = od()
    q = dq([(root, 0)])
    while q:
        node, hd = q.popleft()
        if hd not in topmap: topmap[hd] = node.data
        if node.left: q.append((node.left, hd - 1))
        if node.right: q.append((node.right, hd + 1))
    return [topmap[key] for key in sorted(topmap.keys())]

def bottomview(root):
    if not root: return []
    bottommap = od()
    q = dq([(root, 0)])
    while q:
        node, hd = q.popleft()
        bottommap[hd] = node.data
        if node.left: q.append((node.left, hd - 1))
        if node.right: q.append((node.right, hd + 1))
    return [bottommap[key] for key in sorted(bottommap.keys())]


def leftview(root):
    if not root: return []
    q = dq([(root, 0)])
    res = []
    while q:
        # left view of tree
        for i in range(len(q)):
            node, hd = q.popleft()
            if i == 0: res.append(node.data)
            if node.left: q.append((node.left, hd - 1))
            if node.right: q.append((node.right, hd + 1))
    return res


def rightview(root):
    if not root: return []
    q = dq([(root, 0)])
    res = []
    while q:
        for i in range(len(q)):
            node, hd = q.popleft()
            if i == len(q) - 1: res.append(node.data)
            if node.left: q.append((node.left, hd - 1))
            if node.right: q.append((node.right, hd + 1))
    return res