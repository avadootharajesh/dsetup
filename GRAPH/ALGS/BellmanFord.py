def bellman_ford(graph, start):
    distance = {v: float('inf') for v in graph.get_vertices()}
    distance[start] = 0

    for _ in range(len(graph.get_vertices()) - 1):
        for u, v, w in graph.get_edges():
            if distance[u] + w < distance[v]: distance[v] = distance[u] + w

    # Detect negative-weight cycles ( specfic for Bellman-Ford algorithm )
    for u, v, w in graph.get_edges():
        if distance[u] + w < distance[v]:
            raise ValueError("Graph contains a negative-weight cycle")

    return distance
