'''

Given a, b
Return LCM(a, b)

'''

gcd = lambda a, b: a if b == 0 else gcd(b, a % b)

lcm = lambda a, b: a * b // gcd(a, b)