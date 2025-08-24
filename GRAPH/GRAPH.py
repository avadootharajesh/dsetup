from collections import deque as dq
from collections import defaultdict as dd

# Undirected + non weighted graph
class Graph:
    def __init__(self):
        self.graph = dd(list) # adjacency list
        self.adjacencymatrix = None # adjacency matrix
        
    def setvertices(self, vertices):
        self.vertices = vertices
        self.adjacencymatrix = [[0 for _ in range(vertices)] for _ in range(vertices)]
    
    def addedge(self, u, v):
        self.graph[u].append(v)
        self.graph[v].append(u)
        self.adjacencymatrix[u][v] = 1
        self.adjacencymatrix[v][u] = 1
    
    def printgraph(self):
        for i in range(self.vertices):
            print(f"{i} -> {self.graph[i]}")
        
    
    