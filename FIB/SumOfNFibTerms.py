# Sum of First N Fibonacci Terms

def multiply(a, b):
    result = [[0, 0], [0, 0]]
    result[0][0] = a[0][0] * b[0][0] + a[0][1] * b[0][1]
    result[0][1] = a[0][0] * b[1][0] + a[0][1] * b[1][1]
    result[1][0] = a[1][0] * b[0][0] + a[1][1] * b[0][1]
    result[1][1] = a[1][0] * b[1][0] + a[1][1] * b[1][1]

    a[0][0] = result[0][0]
    a[0][1] = result[0][1]
    a[1][0] = result[1][0]
    a[1][1] = result[1][1]
    

def power(a, n):
    if n == 1: return
    b = [[1, 1], [1, 0]]
    power(a, n // 2)
    multiply(a, a)
    if n % 2 != 0: multiply(a, b)
    

def nthFib(n):
    if n==0: return 0
    elif n==1: return 1
    a = [[1, 1], [1, 0]]
    power(a, n - 1)
    return a[0][0]

# 2:1, 3:2, 4:3, 5:5, 6:8, 7:13, ...

def sumOfFirstNFibs(n):
    s = 0
    for i in range(n):
        s += nthFib(i)
    return s

def sumOfFirstNFibsGeneric(n):
    if n==0: return 0
    elif n==1: return 0
    a = 0
    b = 1
    s = 0
    for _ in range(n-1):
        c = a + b
        a = b
        b = c
        s+=c
    return s