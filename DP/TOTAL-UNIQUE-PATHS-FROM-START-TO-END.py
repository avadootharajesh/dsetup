'''

Given a matrix
Find the total number of unique paths from start to end
where start = (0,0) and end = (n-1, m-1)

'''


# Using Recursion


def uniquePaths(m, n): # m = rows, n = columns
    def helper(i, j):
        if i == 0 and j == 0: return 1
        if i < 0 or j < 0: return 0
        return helper(i-1, j) + helper(i, j-1)
    return helper(m-1, n-1)


# Using Memoization

def uniquePaths(m, n): # m = rows, n = columns
    dp = [[-1] * n for _ in range(m)]
    def helper(i, j):
        if i == 0 and j == 0: return 1
        if i < 0 or j < 0: return 0
        if dp[i][j] != -1: return dp[i][j]
        dp[i][j] = helper(i-1, j) + helper(i, j-1)
        return dp[i][j]
    
    return helper(m-1, n-1)

# Using Tabulation

def uniquePaths(m, n): # m = rows, n = columns
    dp = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            if i == 0 and j == 0: dp[i][j] = 1
            elif i == 0: dp[i][j] = dp[i][j-1]
            elif j == 0: dp[i][j] = dp[i-1][j]
            else: dp[i][j] = dp[i-1][j] + dp[i][j-1]
    return dp[m-1][n-1]


# Using Space Optimization

def uniquePaths(m, n): # m = rows, n = columns
    prev = [0] * n
    # previous upper : prev[i]
    # previous backward : prev[i-1]
    for i in range(m):
        temp = [0] * n
        for j in range(n):
            if i == 0 and j == 0: temp[j] = 1
            elif i == 0: temp[j] = temp[j-1]
            elif j == 0: temp[j] = prev[j]
            else: temp[j] = prev[j] + temp[j-1]
        prev = temp 
        
    return prev[n-1]


# Using formula

def factorial(n):
    res = 1
    for i in range(2, n+1): res *= i
    return res

def uniquePaths(m, n): # m = rows, n = columns
    uniquepaths = 1
    i = n
    while i <= n+m-1: uniquepaths *= i; uniquepaths //= (i - n + 1); i += 1
    return uniquepaths



