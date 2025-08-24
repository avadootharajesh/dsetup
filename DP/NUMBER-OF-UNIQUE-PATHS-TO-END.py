'''

Given a matrix of 0 and -1
Find the number of unique paths from start to end

0 : Travelable
-1 : Not Traversable

'''


# Using Recursion

def uniquepaths(matrix, n, m): # n = rows, m = columns
    def helper(i, j):
        if i == 0 and j == 0: return 1
        if i < 0 or j < 0: return 0
        if matrix[i][j] == -1: return 0
        return helper(i-1, j) + helper(i, j-1)
    return helper(n-1, m-1)


# Using Memoization

def uniquepaths(matrix, n, m): # n = rows, m = columns
    dp = [[-1] * m for _ in range(n)]
    def helper(i, j):
        if i>=0 and j>=0 and matrix[i][j] == -1: return 0
        if i == 0 and j == 0: return 1
        if i < 0 or j < 0: return 0
        if dp[i][j] != -1: return dp[i][j]
        dp[i][j] = helper(i-1, j) + helper(i, j-1)
        return dp[i][j]
    return helper(n-1, m-1)


# Using Tabulation


def uniquepaths(matrix, n, m): # n = rows, m = columns
    dp = [[0] * m for _ in range(n)]
    if matrix[0][0] != -1: dp[0][0] = 1
    for i in range(n):
        for j in range(m):
            if matrix[i][j] == -1: continue
            elif i == 0 and j == 0: continue
            elif i == 0: dp[i][j] = dp[i][j-1]
            elif j == 0: dp[i][j] = dp[i-1][j]
            else: dp[i][j] = dp[i-1][j] + dp[i][j-1]
    return dp[n-1][m-1]


# Using Space Optimization


def uniquepaths(matrix, n, m): # n = rows, m = columns
    prev = [0] * m
    if matrix[0][0] != -1: prev[0] = 1
    for i in range(n):
        curr = [0] * m
        for j in range(m):
            if matrix[i][j] == -1: continue
            elif i == 0 and j == 0: continue
            elif i == 0: curr[j] = curr[j-1]
            elif j == 0: curr[j] = prev[j]
            else: curr[j] = prev[j] + curr[j-1]
        prev = curr

    return prev[m-1]



