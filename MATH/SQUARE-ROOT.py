'''

Given an integer x, return the square root of x rounded down to the nearest integer. The returned integer should be non-negative.

Example 1:
Input: x = 4
Output: 2

'''


def sqrt(x):
    if x == 0: return 0
    l, r = 0, x
    while l <= r:
        mid = (l + r) // 2
        if mid * mid == x: return mid
        elif mid * mid > x: r = mid - 1
        else: l = mid + 1
    return r