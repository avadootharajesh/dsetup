'''

Given two strings
Find the distinct subsequences of string 2 in string 1

'''

# Using recursion

def distinctSubsequences(str1, str2):
    if len(str1) == 0: return 0
    if len(str2) == 0: return 1
    
    def rec(i, j):
        if j<=0: return 1
        if i<=0: return 0
        if str1[i-1] == str2[j-1]: return rec(i-1, j-1) + rec(i-1, j)
        else: return rec(i-1, j)
    
    return rec(len(str1)-1, len(str2)-1)

# Using Tabulation

def distinctSubsequences(str1, str2):
    n = len(str1); m = len(str2)
    
    dp = [[0]*(m + 1) for _ in range(n + 1)]
    dp[0][0] = 1
    
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if str1[i - 1] == str2[j - 1]: dp[i][j] = dp[i - 1][j - 1] + dp[i - 1][j]
            else: dp[i][j] = dp[i - 1][j]
    
    return dp[n][m]

def distinctSubsequences(str1, str2):
    n = len(str1); m = len(str2)
    
    prev = [0]*(m + 1); curr = [0]*(m + 1)
    prev[0] = 1; curr[0] = 1
    
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if str1[i - 1] == str2[j - 1]: curr[j] = prev[j - 1] + prev[j]
            else: curr[j] = prev[j]
        prev = curr; curr = [0] * (m + 1)
    
    return prev[m]

# we can reduce the space complexity

def distinctSubsequences(str1, str2):
    n = len(str1); m = len(str2)
    
    prev = [0]*(m + 1)
    prev[0] = 1
    
    for i in range(1, n + 1):
        for j in range(m, 0, -1): # reversing because we need to go from right to left
            if str1[i - 1] == str2[j - 1]: prev[j] = prev[j - 1] + prev[j]
            else: prev[j] = prev[j] # anyways same
            
    return prev[m]