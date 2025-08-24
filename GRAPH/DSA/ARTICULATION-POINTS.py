'''

Articulation Point in a Graph

An articulation point in a graph is a vertex that, when removed, disconnects the graph into two or more components.

'''


def articulationpoints(n, edges):
    # edges : [(src, dest), ...]
    # graph : adjacency list representation (undirected graph)
    # Approach : Use DFS to find articulation points
    
    adj = [[] for _ in range(n)]
    for i, j in edges: adj[i].append(j), adj[j].append(i)
    
    visited = [False] * n
    tin = [0] * n
    low = [0] * n
    ap = [False] * n
    timer = 0
    
    def dfs(i, parent):
        nonlocal timer
        visited[i] = True
        tin[i] = low[i] = timer
        timer += 1
        child = 0
        for j in adj[i]:
            if j == parent: continue
            if not visited[j]:
                dfs(j, i)
                low[i] = min(low[i], low[j])
                if low[j] >= tin[i]: ap[i] = True
                child += 1
            else: low[i] = min(low[i], tin[j])
        if parent == -1 and child > 1: ap[i] = True
        
    for i in range(n):
        if not visited[i]: dfs(i, -1)
    
    return [i for i in range(n) if ap[i]] if ap else [-1]