def dfs(i, G, visited):
    visited[i] = True
    for j in G[i]:
        if not visited[j]:
            dfs(j, G, visited)
def numberofprovinces(g):
    n = len(g)
    m = len(g[0])
    G = [[] for _ in range(n)]
    for i in range(n):
        for j in range(m):
            if g[i][j] == 1:
                G[i].append(j)
    visited = [False] * n
    provinces = 0
    for i in range(n):
        if not visited[i]:
            provinces += 1
            dfs(i, G, visited)
    return provinces