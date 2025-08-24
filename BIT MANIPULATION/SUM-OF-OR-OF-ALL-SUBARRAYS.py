'''

Sum of OR of all subarrays

'''

def sumofor(arr, n):
    isset = lambda x, i: x&(1<<i)
    res = 0
    
    for i in range(31):
        cnt = 1
        for j in range(n):
            if isset(arr[j], i):
                res += (n-j)*cnt*(1<<i)
                cnt = 0
            else: cnt += 1
    
    return res