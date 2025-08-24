'''

Given an array
Find the xor of sum of all pairs

'''

def xorofsumofpairs(arr, n):
    res = 0
    
    for i in arr: res ^= i*2
    
    return res