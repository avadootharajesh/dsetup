from collections import deque as dq

def distanceofnearestone(grid):
    # given : adjacency matrix of graph
    # task : find distance of nearest one to every cell
    n = len(grid)
    m = len(grid[0])
    dist = [[0 for _ in range(m)] for _ in range(n)]
    vis = [[(True if grid[i][j] == 1 else False) for j in range(m)] for i in range(n)]
    q = dq([(i, j, 0) for i in range(n) for j in range(m) if grid[i][j] == 1])

    while q:
        i, j, d = q.popleft()
        dist[i][j] = d
        for i, j in [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]:
            if 0 <= i < n and 0 <= j < m and not vis[i][j]:
                vis[i][j] = True
                q.append((i, j, d + 1))
    return dist