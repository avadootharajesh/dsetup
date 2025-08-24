'''

Minimum Spanning Tree

Spanning Tree : n nodes, n-1 edges, all nodes are reachable from each other.
2 methodologies
1. Prim's
2. Kruskal's

'''


from collections import deque as dq
from heapq import heappush as push, heappop as pop


def prims(n, root, g):
    # root is the rrot in graph
    # n : number of nodes
    q = dq([(0, root, -1)]) # ( distance, node, parent )
    visited = [False] * n
    
    mst = []
    cost = 0
    
    while q:
        d, u, p = q.popleft()
        if visited[u]: continue
        visited[u] = True
        mst.append((p, u))
        cost += d
        for v, w in g[u]:
            if not visited[v]: q.append((w, v, u))
    
    return cost
    
    