'''

Given an integer x
Return the cube root of x

'''

def cuberoot(x):
    left = 0
    right = x
    if x < 0:
        left = x
        right = -1
    
    while left <= right:
        mid = left + (right - left) // 2
        cube = mid * mid * mid
        if cube == x: return mid
        elif cube < x: left = mid + 1
        else: right = mid - 1
    
    return right