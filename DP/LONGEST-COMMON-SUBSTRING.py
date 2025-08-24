'''

Given two strings
Find the longest common substring

Example 1:

s = abckjlp, p = ackjp
Output: 3
Explanation: The longest common substring is "ack"

'''

def lcs(s1, s2):
    n = len(s1); m = len(s2)
    
    # tabulation
    
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    ans = 0
    
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if s1[i - 1] == s2[j - 1]: dp[i][j] = 1 + dp[i - 1][j - 1]; ans = max(ans, dp[i][j])
    
    ansByTabulation = ans
    
    # space optimization
    
    prev = [0] * (m + 1); curr = [0] * (m + 1)
    
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if s1[i - 1] == s2[j - 1]: curr[j] = 1 + prev[j - 1]; ans = max(ans, curr[j])
            else: curr[j] = 0
        prev = curr; curr = [0] * (m + 1)
    
    ansBySpaceOptimization = ans
    
    return max(ansByTabulation, ansBySpaceOptimization) # Anyways, the answer will be same