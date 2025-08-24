'''

FROG JUMP

You are given an array of integers stones where stones[i] is the size of the ith stone.

You have to jump from the first stone to the last stone by jumping at each step 1 or 2 steps.

Energy consumed to jump a step from stone i to stone j is abs(stones[i] - stones[j]).

Return the min energy to reach the last stone.

'''

# Using Recursion

def frogJump(stones, n):
    def minEnergy(i):
        if i==0: return 0
        left = minEnergy(i-1) + abs(stones[i] - stones[i-1])
        if i>1: right = minEnergy(i-2) + abs(stones[i] - stones[i-2])
        else: right = float('inf')
        return min(left, right)
    return minEnergy(n-1)

# The above approach has Overlapping Subproblems
# If n = 6
# Function takes 5
# It goes to 4, 3
# 4 goes to 3, 2 # 3 is occuring twice
        

# Using Memoization

def frogJump(stones, n):
    dp = [-1] * n
    def minEnergy(i):
        if i==0: return 0
        if dp[i] != -1: return dp[i]
        left = minEnergy(i-1) + abs(stones[i] - stones[i-1])
        if i>1: right = minEnergy(i-2) + abs(stones[i] - stones[i-2])
        else: right = float('inf')
        dp[i] = min(left, right)
        return dp[i]
    return minEnergy(n-1)


# Using Tabulation

def frogJump(stones, n):
    dp = [0] * n
    dp[0] = 0
    for i in range(1, n):
        left = dp[i-1] + abs(stones[i] - stones[i-1])
        right = dp[i-2] + abs(stones[i] - stones[i-2]) if i>1 else float('inf')
        dp[i] = min(left, right)
    return dp[n-1]


# Using Space Optimization

def frogJump(stones, n):
    prev = 0
    prev2 = 0
    for i in range(1, n):
        left = prev + abs(stones[i] - stones[i-1])
        right = prev2 + abs(stones[i] - stones[i-2]) if i>1 else float('inf')
        curr = min(left, right)
        prev2 = prev ; prev = curr
    return prev


