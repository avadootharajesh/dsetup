'''

Given two strings a, b
If a matches with b : return True
Else : return False

a is a pattern string : contains aplhabet and '?' : 1 character, '*' : 0 or more character


'''

# Using recursion

def isMatch(a, b):
    n = len(a); m = len(b)
    
    def rec(i, j):
        if i<0 and j<0: return True
        if i<0 and j>=0: return False
        if i>=0 and j<0:
            for k in range(i+1):
                if a[k] != '*': return False
            return True
        if a[i] == b[j] or a[i] == '?': return rec(i-1, j-1)
        if a[i] == '*': return rec(i-1, j) or rec(i, j-1)
        return False
    
    return rec(n-1, m-1)

# Using Memoization


def isMatch(a, b):
    n = len(a); m = len(b)
    dp = [[-1] * (m+1) for _ in range(n+1)]
    
    def rec(i, j):
        if i<0 and j<0: return True
        if i<0 and j>=0: return False
        if i>=0 and j<0:
            for k in range(i+1):
                if a[k] != '*': return False
            return True
        if dp[i][j] != -1: return dp[i][j]
        if a[i] == b[j] or a[i] == '?':
            dp[i][j] = rec(i-1, j-1); return dp[i][j]
        if a[i] == '*':
            dp[i][j] = rec(i-1, j) or rec(i, j-1); return dp[i][j]
        if dp[i][j] == -1: dp[i][j] = False
        return dp[i][j]
    
    return rec(n-1, m-1)


# Using Memoization - Optimized


def recursionWithMemoization(a, b, i, j, dp):
    if i==0 and j==0: return True
    if i==0 and j>0: return False
    if j==0 and i>0:
        for k in range(i):
            if a[k] != '*': return False
        return True
    if dp[i][j] != -1: return dp[i][j]
    if a[i-1] == b[j-1] or a[i-1] == '?':
        dp[i][j] = recursionWithMemoization(a, b, i-1, j-1, dp); return dp[i][j]
    if a[i-1] == '*':
        dp[i][j] = recursionWithMemoization(a, b, i-1, j, dp) or recursionWithMemoization(a, b, i, j-1, dp); return dp[i][j]
    if dp[i][j] == -1: dp[i][j] = False
    return dp[i][j]
    


def isMatch(a, b):
    
    n = len(a); m = len(b)
    dp = [[False] * (m+1) for _ in range(n+1)]
    
    dp[0][0] = True
    for i in range(1, n+1): dp[i][0] = False
    
    for i in range(1, n+1):
        notAStar = True
        for j in range(1, m+1):
            if a[i-1]!='*': notAStar = False; break
        dp[i][0] = notAStar
    


# Using Tabulation

def isMatch(a, b):
    n = len(a); m = len(b)
    dp = [[False] * (m+1) for _ in range(n+1)]
    
    dp[0][0] = True
    for i in range(1, n+1): dp[i][0] = False
    
    for i in range(1, n+1):
        for j in range(1, m+1):
            
            if a[i-1] == b[j-1] or a[i-1] == '?': dp[i][j] = dp[i-1][j-1]
            elif a[i-1] == '*': dp[i][j] = dp[i-1][j] or dp[i][j-1]
            else: dp[i][j] = False
            
    return dp[n][m]


# Using Space Optimization

def isMatch(a, b):
    n = len(a); m = len(b)
    prev = [False] * (m+1); curr = [False] * (m+1)
    
    prev[0] = True
    for i in range(1, n+1): prev[i] = False
    
    for i in range(1, n+1):
        for j in range(1, m+1):
            
            if a[i-1] == b[j-1] or a[i-1] == '?': curr[j] = prev[j-1]
            elif a[i-1] == '*': curr[j] = prev[j] or curr[j-1]
            else: curr[j] = False
            
        prev = curr; curr = [False] * (m+1)
    
    return prev[m]


        