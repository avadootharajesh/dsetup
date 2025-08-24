'''
Number of distinct islands
You are given an m x n binary matrix grid where grid[i][j] = 1 represents land and grid[i][j] = 0 represents water.

An island is a group of 1's (representing land) connected 4-directionally (horizontal or vertical).

Two islands are distinct if and only if the other one is rotated or flipped.

Return the number of distinct islands.
'''


def numberofdistinctislands(grid):
    n = len(grid)
    m = len(grid[0])
    visited = [[False] * m for _ in range(n)]
    islands = set()
    
    def dfs(ir, ic, i, j, island):
        visited[i][j] = True
        island.append((i-ir, j-ic))
        for i, j in [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)]:
            if 0 <= i < n and 0 <= j < m and grid[i][j] == 1 and not visited[i][j]:
                dfs(ir, ic, i, j)
                
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 1 and not visited[i][j]:
                island = []
                dfs(i, j, i, j, island)
                islands.add(tuple(island))
    
    return len(islands)


                