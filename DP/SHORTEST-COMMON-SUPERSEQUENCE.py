'''

Given two strings
Find the Shortest Common Supersequence

Example 1:

s = abckjlp, p = ackjp
Output: 6
Explanation: The shortest common supersequence is "ackjlp"
 :: ( n - lcs ) + lcs + ( m - lcs ) = n + m - lcs

'''

def scs(s1, s2):
    n = len(s1); m = len(s2)
    
    # tabulation
    
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if s1[i - 1] == s2[j - 1]: dp[i][j] = 1 + dp[i - 1][j - 1]
            else: dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    return n + m - dp[n][m]

'''

What if we need to find the shortest common supersequence string?

'''

def scs(s1, s2):
    n = len(s1); m = len(s2)
    
    # tabulation
    
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    i = n; j = m
    scsstr = ''
    
    while i > 0 and j > 0:
        if s1[i - 1] == s2[j - 1]: dp[i][j] = 1 + dp[i - 1][j - 1]; scsstr = s1[i - 1] + scsstr; i -= 1; j -= 1
        elif dp[i - 1][j] > dp[i][j - 1]: scsstr = s1[i - 1] + scsstr; i -= 1
        else: scsstr = s2[j - 1] + scsstr; j -= 1
    
    while i > 0: scsstr = s1[i - 1] + scsstr; i -= 1
    while j > 0: scsstr = s2[j - 1] + scsstr; j -= 1
    
    return scsstr
    