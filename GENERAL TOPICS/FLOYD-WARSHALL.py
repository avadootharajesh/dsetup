'''

Floyd-Warshall Algorithm

Problem : 
 => find shortest path from every node to all other nodes
 
 => Go recursively via each node
 => dist[i][j] = dist[i][via] + dist[via][j]
 
 => if cost[i][j] < 0 : negative cycle exists.

'''


from collections import deque as dq
from collections import defaultdict as dd

def floydwarshall(n, edges):
    # edges : [(src, dest, weight), ...]
    # graph : adjacency matrix representation ( directed weighted graph )
    
    dist = [[float('inf') for _ in range(n)] for _ in range(n)]
    for i in range(n): dist[i][i] = 0
    for i, j, w in edges: dist[i][j] = w
            
    for via in range(n):
        for i in range(n):
            for j in range(n): dist[i][j] = min(dist[i][j], dist[i][via] + dist[via][j])
                
    for i in range(n):
        if dist[i][i] < 0: return [-1] # negative cycle
                
    for i in range(n):
        for j in range(n):
            if dist[i][j] == float('inf'): dist[i][j] = -1
            
    return dist


def test():
    
    edges = [
        (0, 1, 2),
        (1, 2, 3),
        (1, 0, 1),
        (3, 0, 3),
        (3, 1, 5),
        (3, 2, 4),
    ]
    
    

