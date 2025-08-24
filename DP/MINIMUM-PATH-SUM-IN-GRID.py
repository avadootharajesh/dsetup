'''

Given a matrix of n x m

Find the minimum path sum from (0, 0) to (n-1, m-1)

'''

# Using Recursion

def minimumpathsum(grid, n, m):
    def helper(i, j):
        if i == 0 and j == 0: return grid[0][0]
        if i < 0 or j < 0: return float('inf')
        return grid[i][j] + min(helper(i - 1, j), helper(i, j - 1))
    return helper(n - 1, m - 1)


# Using Memoization


def minimumpathsum(grid, n, m):
    dp = [[-1] * m for _ in range(n)]
    def helper(i, j):
        if i == 0 and j == 0: return grid[0][0]
        if i < 0 or j < 0: return float('inf')
        if dp[i][j] != -1: return dp[i][j]
        dp[i][j] = grid[i][j] + min(helper(i - 1, j), helper(i, j - 1))
        return dp[i][j]
    return helper(n - 1, m - 1)


# Using Tabulation


def minimumpathsum(grid, n, m):
    dp = [[0] * m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            if i == 0 and j == 0: dp[i][j] = grid[0][0]
            else:
                up = dp[i - 1][j] if i > 0 else float('inf')
                left = dp[i][j - 1] if j > 0 else float('inf')
                dp[i][j] = grid[i][j] + min(up, left)
    return dp[n-1][m-1]


# Using Space Optimization


def minimumpathsum(grid, n, m):
    prev = [0] * m
    for i in range(n):
        curr = [0] * m
        for j in range(m):
            if i == 0 and j == 0: curr[j] = grid[0][0]
            else:
                up = prev[j] if i > 0 else float('inf')
                left = curr[j - 1] if j > 0 else float('inf')
                curr[j] = grid[i][j] + min(up, left)
        prev = curr
        
    return prev[m-1]


