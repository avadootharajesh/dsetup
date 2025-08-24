
from collections import defaultdict as dd
from collections import deque as dq

'''
Find eventual safe states in a directed graph

Terminal node : node with no outgoing edges
Safe node : Every possible path from a node leads to a terminal node

return list of safe nodes
'''

def eventualSafeNodes(graph):
    # graph is adjacency list representation
    
    n = len(graph)
    visited = [False] * n
    path = [False] * n
    safenodes = set()
    
    def dfs(u):
        visited[u] = True
        path[u] = True
        for v in graph[u]:
            if not visited[v]:
                if dfs(v):
                    for i in range(n):
                        if path[i]:
                            safenodes.add(i)
                    return True
            elif path[v]:
                for i in range(n):
                    if path[i]:
                        safenodes.add(i)
                return True
        path[u] = False
        return False
    
    for i in range(n):
        if not visited[i]:
            dfs(i)
    
    return [i for i in range(n) if i not in safenodes]

def test():
    g = {
        0 : [1, 2],
        1 : [3],
        2 : [5],
        3 : [0],
        4 : [5],
        5 : [],
        6 : []
    }

    print(eventualSafeNodes(g))
    
test()







'''

Using BFS

Example 1:
            -> 3 -> 5
            
0 -> 1 -> 2    |    |
     A         v    v
     |      -> 4 -> 6 -> 7
     8
       A
    |  |
    v
11<- 9 <- 10

Reverse the graph and apply topological sort
The topo array gives you the answer

'''

def eventualSafeNodes(graph):
    n = len(graph)
    
    indegree = [0] * n
    reversedgraph = dd(list)
    for i in range(n):
        for j in graph[i]:
            reversedgraph[j].append(i)
            indegree[i] += 1
    
    q = dq([i for i in range(n) if indegree[i] == 0]) # taking terminal nodes
    topo = []
    
    while q:
        node = q.popleft()
        topo.append(node)
        for v in reversedgraph[node]:
            indegree[v] -= 1
            if indegree[v] == 0: q.append(v)
    
    return topo