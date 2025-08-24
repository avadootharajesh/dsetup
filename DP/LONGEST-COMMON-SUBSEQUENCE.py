'''

Given two sequences, find the length of longest subsequence present in both of them. Both the strings are of lower case.

Example 1:

Input:
s1 = adebc, dcadb
Output: 3
Explanation: The longest common subsequence is "adb".
Example 2:

Input:
s1 = geeksforgeeks, geeksquiz
Output: 5

'''

def lcs(s1, s2):
    
    n = len(s1); m = len(s2)
    prev = [0] * (m + 1); curr = [0] * (m + 1)
    
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if s1[i - 1] == s2[j - 1]: curr[j] = 1 + prev[j - 1]
            else: curr[j] = max(prev[j], curr[j - 1])
        prev = curr
    
    return prev[m]


'''

What if they ask you to print the longest common subsequence?

'''

def lcs(s1, s2):
    
    n = len(s1); m = len(s2)
    # tabulation
    
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if s1[i - 1] == s2[j - 1]: dp[i][j] = 1 + dp[i - 1][j - 1]
            else: dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    lcslen = dp[n][m]
    
    # backtrack
    
    lcsstr = [''] * lcslen
    i = n; j = m
    while i > 0 and j > 0:
        if s1[i - 1] == s2[j - 1]:
            lcsstr[lcslen - 1] = s1[i - 1]
            i -= 1; j -= 1; lcslen -= 1
        elif dp[i - 1][j] > dp[i][j - 1]: i -= 1
        else: j -= 1
    
    return lcsstr


'''

Using just string

'''

def lcs(s1, s2):
    
    n = len(s1); m = len(s2)
    prev = [0] * (m + 1); curr = [0] * (m + 1)
    
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if s1[i - 1] == s2[j - 1]: curr[j] = 1 + prev[j - 1]
            else: curr[j] = max(prev[j], curr[j - 1])
        prev = curr
    
    lcslen = prev[m]
    
    # backtrack
    
    lcsstr = ''
    i = n; j = m
    while i > 0 and j > 0:
        if s1[i - 1] == s2[j - 1]: lcsstr = s1[i - 1] + lcsstr; i -= 1; j -= 1
        elif prev[j] > curr[j - 1]: i -= 1
        else: j -= 1
    
    return lcsstr