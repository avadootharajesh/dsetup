'''

Given an integer x
Get the binary representation of x
Without using any inbuilt function

'''

def getBinary(x):
    s = ""
    while x > 0:
        s += str(x % 2)
        x //= 2
    
    return s[::-1]