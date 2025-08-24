from collections import defaultdict as dd


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
def burntreefromnode(root, node):
    
    # parent map
    target = node
    parentmap = dd(Node)
    temp = None
    def dfs(node, parent):
        if not node: return
        parentmap[node] = parent
        if node.val == target: temp = node
        dfs(node.left, node)
        dfs(node.right, node)
    dfs(root, None)
    node = temp
    
    # burn the tree
    time = 0
    vis = set([node])
    q = [node]
    while q:
        qlen = len(q)
        unvisited = True
        for i in range(qlen):
            curr = q.pop(0)
            if curr.left and curr.left not in vis:
                unvisited = False
                q.append(curr.left)
                vis.add(curr.left)
            if curr.right and curr.right not in vis:
                unvisited = False
                q.append(curr.right)
                vis.add(curr.right)
            if parentmap[curr] and parentmap[curr] not in vis:
                unvisited = False
                q.append(parentmap[curr])
                vis.add(parentmap[curr])
        if not unvisited: time += 1
        
    return time