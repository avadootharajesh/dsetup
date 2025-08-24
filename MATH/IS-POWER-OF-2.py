'''

Given an integer x
Return true if x is a power of 2, otherwise return false

'''

ispowerof2 = lambda n: n > 0 and (n & (n - 1)) == 0