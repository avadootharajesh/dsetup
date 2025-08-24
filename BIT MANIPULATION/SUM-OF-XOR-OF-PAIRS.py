'''

Given an array

Return the sum of xor of all pairs

Example : [5, 12, 18]
(5^5) = 0
(5^12) = 7
(5^18) = 13
(12^5) = 7
(12^12) = 0
(12^18) = 16
(18^5) = 13
(18^12) = 16
(18^18) = 0

'''


def sumofxorofpairs(arr, n):
    res = 0
    
    for i in range(31):
        bitcount = 0 # number of 1s
        # so, number of 0s = n - number of 1s
        for j in range(n):
            if arr[j]%2: bitcount += 1
            arr[j] = arr[j]>>1
        res += (bitcount*(n-bitcount)*2)*(1<<i)
    
    return res












