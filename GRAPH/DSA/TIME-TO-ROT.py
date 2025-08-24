from collections import deque as dq
def timetorot(g):
    n = len(g)
    m = len(g[0])
    # 0 : no fruit, 1 : apple, 2 : rotten apple
    # directions : up, down, left, right
    vis = [[0] * m for _ in range(n)]
    q = dq([(i, j, 0) for i in range(n) for j in range(m) if g[i][j] == 2])
    freshes = sum(g[i][j] == 1 for i in range(n) for j in range(m))
    
    maxtime = 0
    freshesnew = 0
    while q:
        i, j, time = q.popleft()
        for i, j in [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]:
            if 0 <= i < n and 0 <= j < m and g[i][j] == 1 and not vis[i][j]:
                vis[i][j] = 1
                freshesnew += 1
                q.append((i, j, time + 1))
        maxtime = max(maxtime, time)
    if freshes != freshesnew: return -1
    return maxtime

def test():
    g = [[2,1,1],[1,1,0],[0,1,1]]
    print(timetorot(g))
    
    g = [[2,1,1],[0,1,1],[1,0,1]]
    print(timetorot(g))
    
test()