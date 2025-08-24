import heapq

class Graph:
    def __init__(self):
        self.adjacency = {}

    def add_edge(self, u, v, weight):
        self.adjacency.setdefault(u, []).append((v, weight))
        self.adjacency.setdefault(v, [])  # Ensure all nodes are present

    def neighbors(self, node):
        return self.adjacency.get(node, [])

def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph.adjacency}
    distances[start] = 0
    priority_queue = [(0, start)]
    visited = set()

    while priority_queue:
        current_dist, current_node = heapq.heappop(priority_queue)
        if current_node in visited: continue
        visited.add(current_node)
        for neighbor, weight in graph.neighbors(current_node):
            distance = current_dist + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances