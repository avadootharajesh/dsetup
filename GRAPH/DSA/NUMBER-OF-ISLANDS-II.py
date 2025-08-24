'''

Number of Islands II

Given a list of edges where edges[i] = (u, v)
And also n, m = number of rows and columns

Return the number of islands at each add of island

'''


def numberofislands(edges, n, m):
    
    parent = [i for i in range(n * m)]
    rank = [0] * (n * m)
    
    visited = [[False] * m for _ in range(n)]
    
    def find(u):
        if parent[u] != u: parent[u] = find(parent[u])
        return parent[u]
    
    def union(u, v):
        pu = find(parent, u)
        pv = find(parent, v)
        if pu == pv: return
        if rank[pu] < rank[pv]: parent[pu] = pv
        elif rank[pu] > rank[pv]: parent[pv] = pu
        else:
            parent[pv] = pu
            rank[pu] += 1
        return
    
    belongstosamecomponent = lambda u, v: find(u) == find(v)
    
    numberofislands = 0
    
    for i, j in edges:
        if visited[i][j]: continue
        visited[i][j] = True
        numberofislands += 1
        for r, c in [(i-1, j), (i, j+1), (i+1, j), (i, j-1)]:
            if 0 <= r < n and 0 <= c < m:
                if visited[r][c]:
                    if not belongstosamecomponent(i * m + j, r * m + c):
                        union(i * m + j, r * m + c)
                        numberofislands -= 1

    return numberofislands
        