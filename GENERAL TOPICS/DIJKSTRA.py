'''

Dijkstra's Algorithm

From start node to all nodes, find the shortest path

'''

from collections import deque as dq
from heapq import heappush as push, heappop as pop


def dijkstra(graph, start):
    # graph : adjacency list ( node : [(node, weight)] )
    n = len(graph)
    distance = [float('inf')] * n
    distance[start] = 0
    q = [(0, start)]
    while q:
        d, u = pop(q)
        for v, w in graph[u]:
            alt = d + w
            if alt < distance[v]:
                distance[v] = alt
                push(q, (alt, v))
    return distance
    
    