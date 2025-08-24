def changeOtoX(g):
    n = len(g)
    m = len(g[0])
    visited = [[False] * m for _ in range(n)]
    
    def dfs(i, j):
        visited[i][j] = True
        for i, j in [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)]:
            if 0 <= i < n and 0 <= j < m and g[i][j] == 'O' and not visited[i][j]: dfs(i, j)
    
    for i in range(n):
        if g[i][0] == 'O' and not visited[i][0]: dfs(i, 0)
        if g[i][m - 1] == 'O' and not visited[i][m - 1]: dfs(i, m - 1)
    for j in range(m):
        if g[0][j] == 'O' and not visited[0][j]: dfs(0, j)
        if g[n - 1][j] == 'O' and not visited[n - 1][j]: dfs(n - 1, j)
    for i in range(n):
        for j in range(m):
            if g[i][j] == 'O' and not visited[i][j]: g[i][j] = 'X'
            
    return g



def test():
    g = [
        ['X', 'X', 'X', 'X'],
        ['X', 'O', 'O', 'X'],
        ['X', 'X', 'O', 'X'],
        ['X', 'O', 'X', 'X']
    ]
    
    g = changeOtoX(g)
    
    for i in g: print(*i)
    
test()
            