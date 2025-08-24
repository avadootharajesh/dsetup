'''

Bridges in Graph

Problem : 
 => find all bridges in a graph
 => a bridge is an edge that if removed, the graph would no longer be connected
 => a bridge is a critical link in a graph

'''


def bridges(n, edges):
    
    # As graph starts from 1, n+=1
    n += 1
    
    # edges : [(src, dest), ...]
    # graph : adjacency list representation ( directed graph )
    # approach : use dfs to find the bridges
    
    adj = [[] for _ in range(n)]
    for i, j in edges: adj[i].append(j), adj[j].append(i)
    
    visited = [False] * n
    time = 0
    timein = [0] * n
    lowesttime = [0] * n
    
    bridges = []
    
    def dfs(i, parent):
        nonlocal time
        visited[i] = True
        timein[i] = lowesttime[i] = time
        time += 1
        for j in adj[i]:
            if j == parent: continue
            if not visited[j]:
                dfs(j, i)
                lowesttime[i] = min(lowesttime[i], lowesttime[j])
                if lowesttime[j] > timein[i]: bridges.append((i, j)) # bridge
            else: lowesttime[i] = min(lowesttime[i], timein[j])
    
    for i in range(n):
        if not visited[i]: dfs(i, -1)
    
    return bridges


def test():
    
    n = 12
    edges = [
        (1, 2),
        (1, 4),
        (2, 3),
        (3, 4),
        (4, 5),
        (5, 6),
        (6, 7),
        (7, 8),
        (8, 9),
        (9, 6),
        (8, 10),
        (10, 11),
        (11, 12),
        (12, 10)
    ]
    
    print(bridges(n, edges))
    
    
test()
    