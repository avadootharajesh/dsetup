'''

Bitonic Sequence

Given an array of length n
Find the longest bitonic subsequence

Bitonic sequence is a sequence that is first increasing then decreasing ( not strictly increasing or strictly decreasing )

'''


def longestBitonicSequence(arr, n):
    
    maxlen = 0
    
    leftdp = [1] * n
    rightdp = [1] * n
    
    for i in range(1, n):
        if arr[i] > arr[i-1]:
            leftdp[i] = leftdp[i-1] + 1
        if arr[n-i-1]>arr[n-i]: rightdp[n-i-1] = rightdp[n-i] + 1
        
    for i in range(n-2, -1, -1):
        if arr[i] > arr[i+1]:
            rightdp[i] = rightdp[i+1] + 1
            
    for i in range(n):
        if leftdp[i]>1 and rightdp[i]>1: maxlen = max(maxlen, leftdp[i]+rightdp[i]-1)
    return maxlen