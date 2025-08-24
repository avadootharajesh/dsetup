'''

You are in a sea
Sea has N rocks
You have to jump from one rock to another
You are given an array of rocks size
You are also given K : You can jump K rocks at a time or less than K rocks at a time

Energy consumed to jump a step from rock i to rock j is abs(stones[i] - stones[j])

Return the min energy to reach the last rock

'''

# Using Recursion

def minEnergy(stones, n, k):
    def helper(index):
        if index == 0: return 0
        minsteps = float('inf')
        for jump in range(1, k+1):
            energy = helper(index - jump) + abs(stones[index] - stones[index - jump])
            minsteps = min(minsteps, energy)
        return minsteps
    
    return helper(n-1)

# Using Memoization

def minEnergy(stones, n, k):
    dp = [0] * (n + 1)
    dp[0] = 0
    for i in range(1, n+1):
        minsteps = float('inf')
        for jump in range(1, k+1):
            if i - jump < 0: continue
            energy = dp[i - jump] + abs(stones[i] - stones[i - jump])
            minsteps = min(minsteps, energy)
        dp[i] = minsteps
    return dp[n]


# Using Tabulation

def minEnergy(stones, n, k):
    kpointers = [0] * (k+1)
    for i in range(1, n+1):
        minsteps = float('inf')
        for jump in range(1, k+1):
            if i - jump < 0: continue
            energy = kpointers[jump] + abs(stones[i] - stones[i - jump])
            minsteps = min(minsteps, energy)
        kpointers[0] = minsteps
    return kpointers[0]
            

