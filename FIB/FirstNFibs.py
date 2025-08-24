# First N Fibonacci Terms

def firstNFibs(n):
    if n==0:
        print(0)
    elif n==1:
        print(0)
    elif n==2:
        print(0, 1)
    else:
        a = 0
        b = 1
        print(a, b, end=" ")
        for _ in range(n-2):
            c = a + b
            print(c, end=" ")
            a = b
            b = c