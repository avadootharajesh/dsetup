'''

Making a Large Island

Given a 2D matrix of 0s and 1s.
And also n, m = number of rows and columns

 => Add only 1 land, at any position, and make the largest island possible.
 => Give the area of largest island.
 
 => Using DSU

'''

def largestIsland(grid, n, m):
    
    # DSU by size
    parent = list(range(n * m))
    size = [1] * (n * m)
    count = 0
    
    def find(x):
        if parent[x] != x: parent[x] = find(parent[x])
        return parent[x]
    
    def union(x, y):
        px, py = find(x), find(y)
        if px == py: return
        if size[px] < size[py]: 
            parent[px] = py
            size[py] += size[px]
        else:
            parent[py] = px
            size[px] += size[py]
    
    isbelongstosamecomponent = lambda x, y: find(x) == find(y)
    
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 1:
                for x, y in [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)]:
                    if 0 <= x < n and 0 <= y < m and grid[x][y] == 1:
                        union(i * m + j, x * m + y)
                
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 0:
                components = set()
                for x, y in [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)]:
                    if 0 <= x < n and 0 <= y < m and grid[x][y] == 1: components.add(find(x * m + y))
                count = max(count, 1 + sum(size[c] for c in components))
    
    count = max(count, max(size))
    
    return count
                    