# Finding Nth Fibonacci number

def nthFib(n):
    if n == 0: return 0
    elif n == 1: return 1
    else: return nthFib(n-1) + nthFib(n-2)