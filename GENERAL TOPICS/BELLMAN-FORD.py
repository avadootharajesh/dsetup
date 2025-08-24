'''

Bellman-Ford Algorithm

Problem : 
 => find shortest path from src to all nodes
 => In dijkstra's, if we get a negative weight cycle, then we can't find the shortest path
 => In bellman-ford, we can find the shortest path even if we get a negative weight cycle
 => Used with directed weighted graph
 => Just a simple recursive iteration implementation ( n-1 times )
 
 => Why n-1 times ?
 => We can't find the shortest path if we get a negative weight cycle
 => If the src node in edges is at the last position, all other nodes are updated at next iteration only
 => Example :
   1    1    1    1   
 0 -> 1 -> 2 -> 3 -> 4
 
 Edges : [
     (3, 4, 1),
     (2, 3, 1),
     (1, 2, 1),
     (0, 1, 1)
 ]

'''


from collections import deque as dq
from heapq import heappush as push, heappop as pop

def bellmanford(n, edges, src):
    # edges : [(src, dest, weight), ...]
    
    dist = [float('inf')] * (n+1)
    dist[src] = 0
    
    for _ in range(n-1):
        for src, dest, weight in edges:
            if dist[src] != float('inf') and dist[dest] > dist[src] + weight: dist[dest] = dist[src] + weight
    
    for src, dest, weight in edges:
        if dist[src] != float('inf') and dist[dest] > dist[src] + weight: return [-1]
    
    return dist





def test():
    
    edges = [
        (3, 2, 6),
        (5, 3, 1),
        (0, 1, 5),
        (1, 5, -3),
        (1, 2, -2),
        (3, 4, -2),
        (2, 4, 3)
    ]