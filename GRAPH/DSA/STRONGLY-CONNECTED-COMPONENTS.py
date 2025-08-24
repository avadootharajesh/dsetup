'''

Strongly Connected Components

A graph is said to be strongly connected if there is a path between any two vertices of the graph.
Applicable only for directed graph

'''


def stronglyconnected(n, edges):
    # edges : [(src, dest), ...]
    # graph : adjacency list representation ( directed graph )
    # Approach : Reverse the edges and construct the graph
    # Make a dfs call to find the strongly connected components
    
    adj = [[] for _ in range(n)]
    for i, j in edges: adj[j].append(i)
    
    components = 0
    visited = [False] * n
    st = []
    
    def dfs(i):
        visited[i] = True
        for j in adj[i]:
            if not visited[j]: dfs(j)
        st.append(i)
    
    for i in range(n):
        if not visited[i]: dfs(i)
    
    visited = [False] * n
    
    def dfs2(i):
        visited[i] = True
        for j in reversed(adj[i]):
            if not visited[j]: dfs2(j)
    
    while st:
        i = st.pop()
        if not visited[i]:
            components += 1
            dfs2(i)
    
    return components
    
    
    
    
    