'''

Edit Distance

Given two strings word1 and word2, return the minimum number of operations required to convert word1 to word2.
Operations allowed :
 => Insert a character
 => Remove a character
 => Replace a character

'''

# Using Recursion

def editDistance(word1, word2):
    n = len(word1); m = len(word2)
    
    def rec(i, j):
        if i<0: return j+1
        if j<0: return i+1
        if word1[i] == word2[j]: return rec(i-1, j-1)
        return 1 + min(rec(i, j-1), rec(i-1, j), rec(i-1, j-1))
    
    return rec(n-1, m-1)

# Using Memoization

def editDistance(word1, word2):
    n = len(word1); m = len(word2)
    
    dp = [[-1] * m for _ in range(n)]
    
    def rec(i, j):
        if i<0: return j+1
        if j<0: return i+1
        if dp[i][j] != -1: return dp[i][j]
        if word1[i] == word2[j]:
            dp[i][j] = rec(i-1, j-1); return dp[i][j]
        dp[i][j] = 1 + min(rec(i, j-1), rec(i-1, j), rec(i-1, j-1))
        return dp[i][j]
    
    return rec(n-1, m-1)

# Using Tabulation

def editDistance(word1, word2):
    n = len(word1); m = len(word2)
    
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1): dp[i][0] = i
    for j in range(1, m + 1): dp[0][j] = j
    
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i][j - 1], dp[i - 1][j], dp[i - 1][j - 1])
    
    return dp[n][m]


# Using Space Optimization


def editDistance(word1, word2):
    n = len(word1); m = len(word2)
    
    prev = [i for i in range(m + 1)]; curr = [0]*(m + 1)
    
    for i in range(1, n + 1):
        curr[0] = i
        for j in range(1, m + 1):
            if word1[i - 1] == word2[j - 1]:
                curr[j] = prev[j - 1]
            else:
                curr[j] = 1 + min(curr[j - 1], prev[j], prev[j - 1])
        prev = curr
    
    return prev[m]
        

