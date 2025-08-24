'''

House Robber

You are a professional robber planning to rob houses along a street.
A street is a list of non-negative integers representing the amount of money of each house.
The street is circular in that the last house is connected to the first house and the first house to the last house.

If you rob 2 adjacent houses, you will be caught.

Return the maximum amount of money you can rob without alerting the police.

'''



# Using Recursion

def rob(nums, n):
    # forward recursion from 1 to n-1
    def helper(i):
        if i > n-1: return 0
        if i == n-1: return nums[n-1]
        pick = nums[i] + helper(i+2)
        notpick = helper(i+1)
        return max(pick, notpick)
    
    # backward recursion from n-2 to 0
    def helper2(i):
        if i < 0: return 0
        if i == 0: return nums[0]
        pick = nums[i] + helper2(i-2)
        notpick = helper2(i-1)
        return max(pick, notpick)
    
    return max(helper(1), helper2(n-2))