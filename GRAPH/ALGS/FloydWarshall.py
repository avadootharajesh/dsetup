from itertools import product

def floyd_warshall(graph):
    n = graph.get_vertices()
    dist = [[float('inf')] * n for _ in range(n)]
    for i in range(n): dist[i][i] = 0
    for u, v, w in graph.get_edges(): dist[u][v] = w
    for via, i, j in product(range(n), repeat=3):
        if via != i and via != j and dist[i][via] < float('inf') and dist[via][j] < float('inf'): dist[i][j] = min(dist[i][j], dist[i][via] + dist[via][j])
    return dist
            
    
# Example usage: