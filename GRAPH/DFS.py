# DFS in Graph : adjacency matrix
from collections import deque as dq
from collections import defaultdict as dd

def DFSIterative(G, start):
    visited = [False] * len(G)
    stack = [start]
    dfsorder = []
    while stack:
        u = stack.pop()
        if not visited[u]:
            dfsorder.append(u)
            visited[u] = True
            for i in G[u]:
                if not visited[i]: stack.append(i)
    return dfsorder

def DFSRecursive(G, start):
    visited = [False]*len(G)
    dfsorder = []
    def helper(u):
        visited[u] = True
        dfsorder.append(u)
        for i in G[u]:
            if not visited[i]: helper(i)
    helper(start)
    return dfsorder


# DFS in Graph : adjacency list
from collections import deque as dq
from collections import defaultdict as dd

def DFSIterative(G, start):
    visited = set()
    stack = [start]
    dfsorder = []
    while stack:
        u = stack.pop()
        if not visited[u]:
            dfsorder.append(u)
            visited.add(u)
            for neighbor in G[u]:
                if neighbor not in visited: stack.append(neighbor)
    return dfsorder

def DFSRecursive(G, start):
    visited = set()
    dfsorder = []
    def helper(u):
        visited.add(u)
        dfsorder.append(u)
        for neighbor in G[u]:
            if neighbor not in visited: helper(neighbor)
    helper(start)
    return dfsorder