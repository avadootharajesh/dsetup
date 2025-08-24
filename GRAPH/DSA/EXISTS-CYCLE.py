from collections import defaultdict as dd
from collections import deque as dq

def existsCycle(n, edges):
    g = dd(list)
    for u, v in edges:
        g[u].append(v)
        g[v].append(u)
    visited = [False] * n
    
    def helper(u, parent):
        visited[u] = True
        q = dq([(u, parent)])
        while q:
            node, parent = q.popleft()
            for v in g[node]:
                if not visited[v]:
                    q.append((v, node))
                    visited[v] = True
                elif v != parent:
                    return True
        return False
    
    for i in range(n):
        if not visited[i]:
            if helper(i, -1): return True
    return False


def existsCycle(n, edges):
    g = dd(list)
    for u, v in edges:
        g[u].append(v)
        g[v].append(u)
    visited = [False] * n
    
    def helper(u, parent):
        visited[u] = True
        for v in g[u]:
            if not visited[v]:
                if helper(v, u): return True
            elif v != parent:
                return True
        return False
    
    for i in range(n):
        if not visited[i]:
            if helper(i, -1): return True
    return False




# Directed graph

def existsCycle(n, edges):
    g = dd(list)
    for u, v in edges: g[u].append(v)
    visited = [False] * n
    path = [False] * n
    
    def dfs(u):
        visited[u] = True
        path[u] = True
        for v in g[u]:
            if not visited[v]:
                if dfs(v): return True
            elif path[v]: return True
        path[u] = False
        return False
    
    for i in range(n):
        if not visited[i]:
            if dfs(i): return True
    return False
    
    