'''

You are a ninja who is practicing for a ninja test.
You have 3 activities to perform in n days.
Each activity has a reward on every day.

You can only perform one activity per day.
On next day, you cannot perform the same activity.
You cannot skip any day.

Find the maximum reward you can get.

Given a matrix of size n x 3 : reward matrix of each day.

'''


# Using Recursion


def maxreward(matrix, n):
    def helper(currDay, prevDayTask): 
        if currDay == 0: return max(i for i in matrix[0] if i != prevDayTask)
        res = 0
        for i in range(3):
            if i != prevDayTask:
                res = max(res, matrix[currDay][i] + helper(currDay-1, i))
        return res
    
    return helper(n-1, -1)


# Using Memoization


def maxreward(matrix, n):
    
    def helper(currDay, prevDayTask, dp):
        if currDay == 0: return max(i for i in matrix[0] if i != prevDayTask)
        if dp[currDay][prevDayTask] != -1: return dp[currDay][prevDayTask]
        res = 0
        for i in range(3):
            if i != prevDayTask:
                res = max(res, matrix[currDay][i] + helper(currDay-1, i, dp))
        dp[currDay][prevDayTask] = res
        return res
    
    dp = [[-1]*3 for _ in range(n)]
    
    return helper(n-1, -1, dp)


# Using Tabulation


def maxreward(matrix, n):
    
    dp = [[0]*3 for _ in range(n)]
    
    for i in range(3): dp[0][i] = matrix[0][i]
    
    for i in range(1, n):
        for j in range(3):
            for k in range(3):
                if k != j: dp[i][j] = max(dp[i][j], matrix[i][k] + dp[i-1][k])
    
    return max(dp[n-1])



# Using Space Optimization


def maxreward(matrix, n):
    
    prev = [0]*3
    
    for i in range(3): prev[i] = matrix[0][i]
    
    for i in range(1, n):
        curr = [0]*3
        for j in range(3):
            for k in range(3):
                if k != j: curr[j] = max(curr[j], matrix[i][k] + prev[k])
        prev = curr
    
    return max(prev) 



