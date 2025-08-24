# number of non decreasing subarrays


mod = 1000000007

def numberOfNonDecreasingSubarrays(arr):
    n = len(arr)
    dp = [1] * n
    for i in range(1, n):
        for j in range(i):
            if arr[j] <= arr[i]: dp[i] += dp[j]
    return sum(dp%mod)