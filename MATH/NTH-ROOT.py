'''

Given an integer x
Find the nth root of x

'''

def multiply(a, b, n):
    res = 1
    for i in range(1, n+1):
        res *= a
        if res > b: return -1 # not possible
    if res == b: return 1 # possible
    return 0 # not possible

def nthroot(x, n):
    
    if x == 0: return 0
    
    left = 1
    right = x
    
    while left <= right:
        mid = left + (right - left) // 2
        root = multiply(mid, x, n)
        if root == 1: return mid
        elif root == 0: left = mid + 1
        else: right = mid - 1
    
    return right
        