'''

Maximum Stones Removed with Same Row or Column

You are given a list of stones in a grid where stones[i] = (i, j) represents a stone placed at row i and column j.
Remove a stone from grid if there is at least one other stone in the grid with the same row or column.
Return the largest possible number of stones that can be removed.

 => Using DSU

'''


def removeStones(stones):
    # n : number of stones
    n = len(stones)
    
    maxrow, maxcol = 0, 0
    for i, j in stones:
        maxrow = max(maxrow, i)
        maxcol = max(maxcol, j)
    
    parent = list(range(maxrow + maxcol + 2))
    size = [1] * (maxrow + maxcol + 2)
    
    def find(x):
        # print(x)
        # print(parent[x])
        if parent[x] != x: parent[x] = find(parent[x])
        return parent[x]
    
    def union(x, y):
        # print(x, y)
        px, py = find(x), find(y)
        if px == py: return
        if size[px] < size[py]: parent[px] = py; size[py] += size[px]
        else: parent[py] = px; size[px] += size[py]
    
    isbelongstosamecomponent = lambda x, y: find(x) == find(y)
    isfinalparent = lambda x: find(x) == x
    
    storenodes = {}
    for i, j in stones:
        # print(i, j)
        c = j + maxrow + 1
        union(i, c)
        storenodes[i] = True
        storenodes[c] = True
    
    count = 0
    for i, j in storenodes.items():
        if isfinalparent(i): count += 1
        
    return n - count


def test():
    
    stones = [
        (0, 0), (0, 2), (1, 3), (3, 0), (3, 2), (4, 3)
    ]
    
    result = removeStones(stones)
    print("result has arrived")
    print(result)
    
    
test()
    
    
        

