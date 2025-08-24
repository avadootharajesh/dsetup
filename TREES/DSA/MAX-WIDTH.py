from collections import deque as dq

def maxwidth(root):
    if not root: return 0
    maxWidth = 0
    q = dq([(root, 0)])
    while q:
        f = 0
        l = 0
        minHd = q[0][1]
        qlen = len(q)
        for i in range(qlen):
            node, hd = q.popleft()
            curHd = hd - minHd
            if i == 0: f = curHd
            if i == qlen - 1: l = curHd
            if node.left: q.append((node.left, 2*curHd + 1))
            if node.right: q.append((node.right, 2*curHd + 2))
        maxWidth = max(maxWidth, l - f + 1)
    return maxWidth