'''

Given an array of stock prices
Find the maximum profit by buying and selling the stocks

At max, you can only make 1 transaction

Transaction : [buy, sell]
Transaction fee : fee

Maximize the net profit

net profit = profit - fee


'''



# Using Memoization


def maxProfit(prices, fee):
    n = len(prices)
    
    dp = [[-1] * 2 for _ in range(n)]
    
    if n == 0: return 0
    
    def helper(i, bought):
        if i == n: return 0
        if dp[i][bought] != -1: return dp[i][bought]
        
        if bought: dp[i][bought] = max(prices[i] + helper(i + 1, False) - fee, helper(i + 1, True))
        else: dp[i][bought] = max(-prices[i] + helper(i + 1, True), helper(i + 1, False))
        
        return dp[i][bought]
    
    return helper(0, False)


# Using Tabulation


def maxProfit(prices, fee):
    
    n = len(prices)
    
    dp = [[0] * 2 for _ in range(n)]
    
    if n == 0: return 0
    
    for i in range(n - 1, -1, -1):
        for bought in range(2):
            if bought: dp[i][bought] = max(prices[i] + dp[i + 1][0] - fee, dp[i + 1][1])
            else: dp[i][bought] = max(-prices[i] + dp[i + 1][1], dp[i + 1][0])
    
    return dp[0][0]


# Using Space Optimization

def maxProfit(prices, fee):
    
    n = len(prices)
    
    if n == 0: return 0
    
    ahead = [0] * 2
    curr = [0] * 2
    
    for i in range(n - 1, -1, -1):
        for bought in range(2):
            if bought: curr[bought] = max(prices[i] + ahead[0] - fee, ahead[1])
            else: curr[bought] = max(-prices[i] + ahead[1], ahead[0])
        ahead = curr
    
    return curr[0]


