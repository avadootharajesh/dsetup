'''

Lonhest Increasing Subsequence

'''


# Using Recursion

def lis(a, n):
    
    def rec(i, prev):
        if i==n: return 0
        length = rec(i+1, prev)
        if prev == -1 or a[i]>a[prev]: length = max(length, 1+rec(i+1, i))
        return length
    
    rec(0, -1)
    
    
# Using Memoization

def lis(a, n):
    
    def rec(i, prev):
        if i==n: return 0
        if dp[i][prev+1] != -1: return dp[i][prev-1]
        length = rec(i+1, prev)
        if prev == -1 or a[i]>a[prev]: length = max(length, 1+rec(i+1, i))
        dp[i][prev+1] = length
        return dp[i][prev+1]
    
    dp = [[-1]*n for _ in range(n)]
    return rec(0, -1)

