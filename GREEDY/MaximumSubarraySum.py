# Find the maximum subarray sum in an array
# Subarray is a contiguous part of an array
# Subarray sum = Sum of all elements in the subarray
# along with start and end indices : lexicographically smallest

def maxSubarraySum(arr):
    n = len(arr)
    if n == 0: return 0
    currentSum = 0
    maxSum = float('-inf')
    start = 0
    smalleststart = 0
    smallestend = 0
    for i in range(n):
        if currentSum < 0:
            start = i
            currentSum = arr[i]
        else: currentSum += arr[i]
        if (
            currentSum > maxSum or (
                currentSum == maxSum and (
                    start < smalleststart or (
                        start == smalleststart and i < smallestend
                    )
                )
            )
        ):
            maxSum = currentSum
            smalleststart = start
            smallestend = i
    return maxSum, smalleststart, smallestend