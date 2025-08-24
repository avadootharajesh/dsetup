'''

Given an array of stock prices
Find the maximum profit by buying and selling 1 stock

At max, you can only make 1 transaction

Transaction : [buy, sell]

Maximize the profit

'''

def maxProfit(prices):
    n = len(prices)
    
    maxprofit = 0
    
    curr = prices[0]
    
    for i in range(1, n): maxprofit = max(maxprofit, prices[i] - curr); curr = min(curr, prices[i])
    
    return maxprofit