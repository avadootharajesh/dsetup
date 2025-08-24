'''

Given an array of stock prices
Find the maximum profit by buying and selling the stocks
You can buy and sell as many times as you want


'''


# Using Recursion

def maxProfit(prices):
    n = len(prices)
    
    def helper(i, buy):
        if i == n: return 0
        if buy: return max(-prices[i] + helper(i + 1, False), helper(i + 1, True))
        return max(prices[i] + helper(i + 1, True), helper(i + 1, False))
    
    return helper(0, True)


# Using Memoization

def maxProfit(prices):
    n = len(prices)
    
    def helper(i, buy):
        if i == n: return 0
        if dp[i][buy] != -1: return dp[i][buy]
        if buy: dp[i][buy] = max(-prices[i] + helper(i + 1, False), helper(i + 1, True))
        else: dp[i][buy] = max(prices[i] + helper(i + 1, True), helper(i + 1, False))
        return dp[i][buy]
    
    dp = [[-1] * 2 for _ in range(n + 1)]
    return helper(0, True)


# Using Tabulation

def maxProfit(prices):
    n = len(prices)
    dp = [[0] * 2 for _ in range(n + 1)]
    
    for i in range(n - 1, -1, -1):
        for buy in range(2):
            if buy: dp[i][buy] = max(0+dp[i+1][1], -prices[i]+dp[i+1][0])
            else: dp[i][buy] = max(prices[i]+dp[i+1][1], 0+dp[i+1][0])
            
    return dp[0][0]



# Using Space Optimization


def maxProfit(prices):
    n = len(prices)
    
    prev = [0] * 2
    curr = [0] * 2
    
    for i in range(n - 1, -1, -1):
        for buy in range(2):
            if buy: curr[buy] = max(0+prev[1], prices[i]+prev[0])
            else: curr[buy] = max(-prices[i]+prev[1], 0+prev[0])
        prev = curr
    
    return curr[0]