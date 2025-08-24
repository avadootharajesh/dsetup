'''

Given 2 integers x and n
Return x raised to the power n

'''

def power(x, n):
    if n==0: return 1
    a = x * power(x, n//2)
    if n%2 == 0: return (x*x)%1000000007
    else: return (x*x*a)%1000000007