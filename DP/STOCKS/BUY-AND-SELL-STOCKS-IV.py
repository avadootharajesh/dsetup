'''

Given an array of stock prices
Find the maximum profit by buying and selling the stocks
You can perform at most k transactions

Transaction : [buy, sell]

Maximize the profit

'''


# Using Recursion | Memoization | TLE

def maxProfit(prices, k) -> int:
    
    n = len(prices)
    
    def helper(i, buy, trans):
        if i == n or trans == 0: return 0
        if dp[i][buy][trans] != -1: return dp[i][buy][trans]
        
        if buy: dp[i][buy][trans] = max(prices[i] + helper(i + 1, False, trans-1), helper(i + 1, True, trans))
        else: dp[i][buy][trans] = max(-prices[i] + helper(i + 1, True, trans), helper(i + 1, False, trans))
        return dp[i][buy][trans]
    
    dp = [[[-1] * (k + 1) for _ in range(2)] for _ in range(n)]
    return helper(0, False, k)


# Using Tabulation


def maxProfit(prices, k) -> int:
    
    n = len(prices)
    
    dp = [[[-1] * (k + 1) for _ in range(2)] for _ in range(n + 1)]
    
    for i in range(n-1, -1, -1):
        for buy in range(2):
            for trans in range(1, k+1):
                
                if buy: dp[i][buy][trans] = max(prices[i] + dp[i+1][0][trans-1], dp[i+1][1][trans]) 
                else: dp[i][buy][trans] = max(-prices[i] + dp[i+1][1][trans], dp[i+1][0][trans])
    
    return dp[0][1][k]


# Using Space Optimization

def maxProfit(prices, k) -> int:
    
    n = len(prices)
    
    prev = [[0] * (k + 1) for _ in range(2)]
    curr = [[0] * (k + 1) for _ in range(2)]
    
    for i in range(n-1, -1, -1):
        for buy in range(2):
            for trans in range(1, k+1):
                
                if buy: curr[buy][trans] = max(prices[i] + prev[0][trans-1], prev[1][trans]) 
                else: curr[buy][trans] = max(-prices[i] + prev[1][trans], prev[0][trans])
            
            prev = curr; curr = [[0] * (k + 1) for _ in range(2)]
    
    return prev[1][k]









