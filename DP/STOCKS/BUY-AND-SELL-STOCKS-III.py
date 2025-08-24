'''

Given an array of stock prices
Find the maximum profit by buying and selling the stocks

At max, you can only make 2 transactions

Transaction : [buy, sell]

Maximize the profit

'''


# Using Memoization


def maxProfit(prices):
    n = len(prices)
    
    dp  = [[[-1]*3 for _ in range(2)] for _ in range(n)]
    
    def helper(i, buy, trans):
        if i==n or trans == 0: return 0
        if dp[i][buy][trans] != -1: return dp[i][buy][trans]
        
        if buy: dp[i][buy][trans] = max(-prices[i] + helper(i+1, False, trans), helper(i+1, True, trans))
        else: dp[i][buy][trans] = max(prices[i] + helper(i+1, True, trans-1), helper(i+1, False, trans))
        return dp[i][buy][trans]
    
    return helper(0, True, 2)

# Using Tabulation

def maxProfit(prices):
    n = len(prices)
    
    dp = [[[0]*3 for _ in range(2)] for _ in range(n)]
    
    for i in range(n-1, -1, -1):
        for buy in range(2):
            for trans in range(1, 3):
                if buy: dp[i][buy][trans] = max(prices[i] + dp[i+1][False][trans-1], dp[i+1][True][trans])
                else: dp[i][buy][trans] = max(-prices[i] + dp[i+1][True][trans], dp[i+1][False][trans])
    return dp[0][False][2]


# Keep a track of the number of transactions made so far

# Using Space Optimization

def maxProfit(prices):
    n = len(prices)
    
    prev = [[0]*3 for _ in range(2)]
    curr = [[0]*3 for _ in range(2)]
    
    for i in range(n-1, -1, -1):
        for buy in range(2):
            for trans in range(1, 3):
                if buy: curr[buy][trans] = max(prev[1][trans], prices[i] + prev[0][trans-1])
                else: curr[buy][trans] = max(prev[0][trans], -prices[i] + prev[1][trans])
            
            prev = curr
            
    return prev[0][2]
    
    

