from collections import defaultdict as dd
from collections import deque as dq

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def allNodesDistanceK(root, src, k):
    if not root: return []
    if k < 0: return []
    if k == 0: return [src]

    # Compute Parents
    pmap = dd(Node)
    q = dq([root])
    while q:
        node = q.popleft()
        if node.left:
            pmap[node.left] = node
            q.append(node.left)
        if node.right:
            pmap[node.right] = node
            q.append(node.right)

    # BFS
    vis = dd(bool)
    vis[src] = True
    q = dq([src])
    currlevel = 0
    
    while q:
        qlen = len(q)
        if currlevel == k: break
        for i in range(qlen):
            node = q.popleft()
            if node.left and not vis[node.left]:
                vis[node.left] = True
                q.append(node.left)
            if node.right and not vis[node.right]:
                vis[node.right] = True
                q.append(node.right)
            if pmap[node] and not vis[pmap[node]]:
                vis[pmap[node]] = True
                q.append(pmap[node])
        currlevel += 1
    
    return [node.data for node in q]