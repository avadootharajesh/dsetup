from collections import defaultdict as dd
from collections import deque as dq

'''
Is bipartite graph?

A bipartite graph is a graph whose vertices can be colored in two colors such that no two adjacent vertices have the same color.

Given an undirected graph, check whether it is bipartite or not.
'''

def isbipartite(graph):
    # converting graph to adjacency list
    n = len(graph)
    m = len(graph[0])
    g = dd(list)
    for i in range(n):
        for j in range(m):
            if graph[i][j] == 1:
                g[i].append(j)
                g[j].append(i)
    
    # checking if graph is bipartite or not
    q = dq([1])
    colors = [-1] * (n + 1)
    colors[1] = 1
    
    while q:
        node = q.popleft()
        for v in g[node]:
            if colors[v] == -1:
                colors[v] = 1 - colors[node]
                q.append(v)
            elif colors[v] == colors[node]:
                return False
    return True




# using DFS

def isbipartite(graph):
    n = len(graph)
    m = len(graph[0])
    g = dd(list)
    for i in range(n):
        for j in range(m):
            if graph[i][j] == 1:
                g[i].append(j)
                g[j].append(i)
    
    # checking if graph is bipartite or not
    visited = [False] * (n + 1)
    colors = [-1] * (n + 1)
    colors[1] = 1
    
    def dfs(node, color):
        colors[node] = color
        for v in g[node]:
            if colors[v] == -1:
                if not dfs(v, 1 - color): return False
            elif colors[v] == colors[node]: return False
        return True
    
    for i in range(1, n + 1):
        if colors[i] == -1:
            if not dfs(i, 0):
                return False
    return True