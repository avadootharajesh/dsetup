'''

Dijkstra's Algorithm:

The algorithm works by finding the shortest path to each node from the source node.

Time Complexity: O(n^2)

Space Complexity: O(n)

'''

from sortedcontainers import SortedSet as sset
import heapq as hq

def dijkstra(graph, source):
    n = len(graph)
    dist = [float('inf')] * n
    dist[source] = 0
    pq = sset()
    pq.add((0, source))
    while pq:
        d, u = pq.pop()
        for v, w in graph[u]:
            alt = d + w
            if alt < dist[v]:
                if dist[v] != float('inf'): pq.discard((dist[v], v))
                dist[v] = alt
                pq.add((alt, v))
    return dist


'''

What if you are asked to return the shortest path from src to last node?

'''


def shortestpath(graph, source):
    # graph shape : node : [(node, weight), ...]
    n = len(graph)
    dist = [float('inf')] * n
    dist[source] = 0
    pq = [(0, source)]
    parent = [i for i in range(n+1)]
    while pq:
        d, u = hq.heappop(pq)
        for v, w in graph[u]:
            alt = d + w
            if alt < dist[v]:
                dist[v] = alt
                parent[v] = u
                hq.heappush(pq, (alt, v))
    
    if dist[-1] == float('inf'): return [-1]
    
    path = []
    node = n
    while parent[node] != node:
        path.append(node)
        node = parent[node]
    path.append(source)
    path.reverse()
    return path
