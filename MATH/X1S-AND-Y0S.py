'''

Given a list of (a, b) pairs
Print for each pair, the number that has a 1s and b 0s followed.

'''

def solve(queries):
    mod = 1000000007
    maxl = 0
    for a, b in queries: maxl = max(maxl, a, b)
    dp = [1] * (maxl + 1)
    for i in range(1, maxl + 1): dp[i] = ( dp[i - 1] * 2 ) % mod
    for a, b in queries:
        if a == 0: print(0)
        elif b == 0: print(dp[0])
        else: print((dp[a-1]<<b)%mod)