'''

Given an integer x
Count the number of set bits in x

'''

def countSetBits(x):

    count = 0
    while x > 0: x = x & (x - 1); count += 1
    return count