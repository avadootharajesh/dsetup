from collections import deque as dq
def dfs(i, j, grid, m, n):
    if i < 0 or j < 0 or i >= m or j >= n or grid[i][j] == 0: return
    grid[i][j] = 0
    dfs(i + 1, j, grid, m, n)
    dfs(i - 1, j, grid, m, n)
    dfs(i, j + 1, grid, m, n)
    dfs(i, j - 1, grid, m, n)
    dfs(i + 1, j + 1, grid, m, n)
    dfs(i - 1, j - 1, grid, m, n)
    dfs(i + 1, j - 1, grid, m, n)
    dfs(i - 1, j + 1, grid, m, n)

def numberofislands(grid):
    m = len(grid)
    n = len(grid[0])
    islands = 0
    for i in range(m):
        for j in range(n):
            if grid[i][j] == 1:
                islands += 1
                dfs(i, j, grid, m, n)
    return islands

def test():
    grid = [[1,1,0,0,0],[1,1,0,0,0],[0,0,1,0,0],[0,0,0,0,1]]
    print(numberofislands(grid))
    
test()