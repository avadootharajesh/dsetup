from collections import deque as dq

'''
Given a graph, check if it is cyclic or not.

Given a directed graph, a cycle is a path in the graph that starts and ends at the same node.
'''

def iscyclic(graph):
    # graph : adjacency list representation
    
    n = len(graph)
    indegrees = [0] * n
    for i in range(n):
        for j in graph[i]:
            indegrees[j] += 1
    q = dq([])
    for i in range(n):
        if indegrees[i] == 0:
            q.append(i)
    c = 0
    if len(q) == 0:
        return True
    while q:
        i = q.popleft()
        c += 1
        for j in graph[i]:
            indegrees[j] -= 1
            if indegrees[j] == 0:
                q.append(j)
    return c != n
    