'''

Given an array of integers nums, return the maximum sum of non-adjacent elements in nums.

'''

# Using Recursion

def maxSumNonAdjacent(nums):
    def helper(i):
        if i<0: return 0
        if i==0: return nums[0]
        pick = nums[i] + helper(i-2)
        notpick = helper(i-1)
        return max(pick, notpick)
    
    return helper(len(nums)-1)


# Using Memoization

def maxSumNonAdjacent(nums):
    def helper(i):
        if i<0: return 0
        if i==0: return nums[0]
        if dp[i] != -1: return dp[i]
        pick = nums[i] + helper(i-2)
        notpick = helper(i-1)
        dp[i] = max(pick, notpick)
        return dp[i]
    
    dp = [-1] * len(nums)
    return helper(len(nums)-1)


# Using Tabulation


def maxSumNonAdjacent(nums):
    dp = [0] * len(nums)
    dp[0] = nums[0]
    for i in range(1, len(nums)):
        pick = nums[i] + 0 if i-2<0 else dp[i-2] ; notpick = dp[i-1]
        dp[i] = max(pick, notpick)
    return dp[-1]


# Using Space Optimization


def maxSumNonAdjacent(nums):
    prev = nums[0]
    prev2 = 0
    for i in range(1, len(nums)):
        pick = nums[i] + 0 if i-2<0 else prev2; notpick = prev
        curr = max(pick, notpick)
        prev2 = prev ; prev = curr
    return prev



