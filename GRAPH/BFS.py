# BFS for Graphs : adjacency matrix
from collections import deque as dq
from collections import defaultdict as dd

def BFS(G, start):
    visited = [False] * len(G)
    queue = dq([start])
    visited[start] = True
    bfsorder = []
    while queue:
        u = queue.popleft()
        bfsorder.append(u)
        for neighbor, isconnected in enumerate(G[u]):
            if isconnected and not visited[neighbor]:
                queue.append(neighbor)
                visited[neighbor] = True
    return bfsorder

# BFS for Graphs : adjacency list
from collections import deque as dq
from collections import defaultdict as dd

def BFS(G, start):
    visited = set([start])
    queue = dq([start])
    bfsorder = []
    while queue:
        u = queue.popleft()
        bfsorder.append(u)
        for neighbor in G[u]:
            if neighbor not in visited:
                queue.append(neighbor)
                visited.add(neighbor)
    return bfsorder


