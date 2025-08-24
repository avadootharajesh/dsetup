'''

GCD of two numbers

Euclidean Algorithm

'''


def gcd(a, b):
    while b: a, b = b, a % b
    return a

gcd = lambda a, b: a if b == 0 else gcd(b, a % b)