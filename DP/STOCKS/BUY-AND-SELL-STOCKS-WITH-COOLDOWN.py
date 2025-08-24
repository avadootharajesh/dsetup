'''


Given an array of stock prices
Find the maximum profit by buying and selling the stocks

Cooldown : You cannot buy a stock on the very next day of selling a stock

As many transactions as you want

Transaction : [buy, sell]

Maximize the profit

'''


# Using Memoization

def maxProfit(prices):
    n = len(prices)
    dp = [[-1] * 2 for _ in range(n)]
    
    def helper(i, buy):
        if i>=n: return 0
        if dp[i][buy] != -1: return dp[i][buy]
        
        if buy: dp[i][buy] = max(prices[i] + helper(i + 2, False), helper(i + 1, True))
        else: dp[i][buy] = max(-prices[i] + helper(i + 1, True), helper(i + 1, False))
        return dp[i][buy]
    
    return helper(0, True)


# Using Tabulation

def maxProfit(prices):
    
    n = len(prices)
    dp = [[0] * 2 for _ in range(n)]
    
    for i in range(n - 1, -1, -1):
        for buy in range(2):
            if buy: dp[i][buy] = max(prices[i] + dp[i + 2][0], dp[i + 1][1])
            else: dp[i][buy] = max(-prices[i] + dp[i + 1][1], dp[i + 1][0])
            
    return dp[0][0]


# Using Space Optimization

def maxProfit(prices):
    
    n = len(prices)
    
    prevprev = [0] * 2
    prev = [0] * 2
    curr = [0] * 2
    
    for i in range(n - 1, -1, -1):
        for buy in range(2):
            if buy: curr[buy] = max(prices[i] + prevprev[0], prev[1])
            else: curr[buy] = max(-prices[i] + prev[1], prev[0])
        
        prevprev = prev; prev = curr; curr = prevprev
        
    return curr[0]


