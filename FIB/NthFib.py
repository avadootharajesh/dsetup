# Nth Fib






m = 1000000007

def multiply(a, b):
    c = [
        [0, 0],
        [0, 0]
    ]
    c[0][0] = a[0][0]*b[0][0] + a[0][1]*b[0][1]
    c[0][1] = a[0][0]*b[1][0] + a[0][1]*b[1][1]
    c[1][0] = a[1][0]*b[0][0] + a[1][1]*b[0][1]
    c[1][1] = a[1][0]*b[1][0] + a[1][1]*b[1][1]

    a[0][0] = c[0][0]
    a[0][1] = c[0][1]
    a[1][0] = c[1][0]
    a[1][1] = c[1][1]
    
def powerIterative(a, n):
    if n == 0: return
    b = [[1, 0], 
         [0, 1]]
    while n > 0:
        if n % 2 == 1:
            multiply(b, a)
        multiply(a, a)
        n //= 2
    a[0][0] = b[0][0]
    a[0][1] = b[0][1]
    a[1][0] = b[1][0]
    a[1][1] = b[1][1]
    return a
    


def power(a, n):
    if n==1: return
    b = [
        [1, 1],
        [1, 0]
    ]
    power(a, n//2)
    multiply(a, a)
    if n%2 != 0: multiply(a, b)


def nthFib(n):
    a = [
        [1, 1],
        [1, 0]
    ]
    power(a, n-1)
    return a[0][0]

# print(nthFib(6))


# By default, algorithm starts from n = 1, nth = 1 :: n=2, nth = 2 :: n=3, nth = 3 :: n=4, nth = 5
# that is, 1:1, 2:2, 3:3, 4:5, 5:8, ...

# Therefore :
# Case 1: if your sequence is 0:0, 1:1, 2:1, 3:2, 4:3, ...
 # then, code:
 # if n==0: return 0
 # else: return nthFib(n+1)
# Case 2: if your sequence is 0:1, 1:1, 2:2, 3:3, 4:5, ...
 # then, code:
 # if n==0: return 1
 # else: return nthFib(n+1)
# Case 3: if your sequence is 0:1, 1:2, 2:3, 3:5, 4:8, ...
 # then, code:
 # return nthFib(n+2)
# Case 4: if your sequence is 1:1, 2:1, 3:2, 4:3, 5:5, ...
 # then, code:
 # if n==1: return 1
 # return nthFib(n+1)
# Case 5: if your sequence is 1:1, 2:2, 3:3, 4:5, 5:8, ...
 # then, code:
 # return nthFib(n+1)
# Case 6: if your sequence is 1:0, 2:1, 3:1, 4:2, 5:3, ...
 # then, code:
 # if n==1: return 0
 # elif n==2: return 1
 # else: return nthFib(n-1)

# def findNthFib(n):
#     # n starts from 0
#     # fib series : 0, 1, 1, 2, 3, ...
#     if n == 0: return 0
#     else: return nthFib(n+1)
    
# print(findNthFib(2))

def fastdoubling(n):
    a, b = 0, 1
    for i in range(n.bit_length() - 1, -1, -1):
        c, d = a * (b * 2 - a), a * a + b * b
        if n & (1 << i):
            a, b = d, c + d
        else: a, b = c, d
    return a
# print(fastdoubling(3))

#  upto 70
from math import sqrt
root5 = sqrt(5)
phi = (1 + root5) / 2
psi = (1 - root5) / 2
binetsFib = lambda n: int((phi ** n - psi ** n) / root5 + 0.5)
    # or return round((phi ** n - psi ** n) / root5)


# best implementation
from functools import cache

print(repr(cache))





















