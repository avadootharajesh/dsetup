from collections import deque as dq

'''
No of Enclaves
You are given an m x n binary matrix grid, where 0 represents a sea cell and 1 represents a land cell.

A move consists of walking from one land cell to another adjacent (4-directionally) land cell or walking from a land cell to a sea cell.

Return the number of land cells in grid for which we cannot walk out of the grid (4-directionally).

'''

def numberofenclaves(grid):
    n = len(grid)
    m = len(grid[0])
    visited = [[False] * m for _ in range(n)]
    q = dq()
    for i in range(n):
        for j in range(m):
            if (i==0 or i==n-1 or j==0 or j==m-1) and (grid[i][j]==1):
                visited[i][j] = True
                q.append((i, j))
    while q:
        i, j = q.popleft()
        for i, j in [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]:
            if 0 <= i < n and 0 <= j < m and grid[i][j] == 1 and not visited[i][j]:
                    visited[i][j] = True
                    q.append((i, j))
                    
    count = 0
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 1 and not visited[i][j]:
                count += 1
                    
    return count


def test():
    grid = [
        [0, 0, 0, 1],
        [0, 1, 1, 0],
        [0, 1, 1, 0],
        [0, 0, 0, 0],
        [1, 0, 1, 0]
    ]
    print(numberofenclaves(grid))
    
test()