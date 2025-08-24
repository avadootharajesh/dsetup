from math import sqrt

def isprime(n):
    
    if n<1000000000000:
        if n<2: return False
        if n<=3: return True
        if n%2==0 or n%3==0: return False
        for i in range(5, int(n**0.5)+1, 6):
            if n%i == 0 or n%(i+2) == 0: return False
        return True
    
    if n&1==0 or n%3==0: return False
        
        

    def millerrabin(n, bases):
        
        start = 0
        end = n-1
        while end%2==0:
            end = end//2
            start += 1
        
        def iscomposite(base):
            p = pow(base, end, n)
            if p==1 or p==n-1: return False
            for _ in range(start-1):
                p = pow(p, 2, n)
                if p==n-1: return False
            return True
        
        for i in bases:
            if n%i==0 or iscomposite(i): return False
            
        return True
    
    # sample 2s
    # 2^10 = 10^3
    # 2^20 = 10^6
    # 2^30 = 10^9
    # 2^200 = 10^60
    # 2^1000 = 10^300
    
    # 2, 3, 5, 7
    # 11, 13, 17, 19
    # 23, 29
    # 31, 37
    # 41, 43, 47
    # 53, 59
    # 61, 67
    # 71, 73, 79
    # 83, 89
    # 97
    bases = []
    
    # upto 160
    # 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47
    # 53, 59, 61, 67, 71, 73, 79, 83, 89, 97
    # 101, 103, 107, 109, 113, 127
    # 131, 137, 139, 149, 151, 157
    # 163, 167, 173, 179, 181
    # 191, 193, 197, 199
    
    
    if n<2**64: bases = [2, 325, 9375, 28178, 450775, 9780504, 1795265022] # n<10**18
        # elif n<2**128: bases = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37] # n<10**36
        # elif n<2**256: bases = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 47, 53, 59, 67, 71, 73, 79, 97, 103, 127]
        # elif n<2**512: bases = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 47, 53, 59, 67, 71, 73, 79, 97, 103, 127, 131, 137]
        # elif n<2**1024: bases = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 47, 53, 59, 67, 71, 73, 79, 97, 103, 127, 131, 137, 139, 149, 157]
    bases = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 47, 53, 59, 67, 71, 73, 79, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199]
        
    return millerrabin(n, bases)
    


def nextPrime(n):
    if n<2: return 2
    n+=1
    if n&1==0: n+=1
    while not isprime(n): n+=2
    return n

def test():
    
    n = 8542363158965324178596442315863697412514786522339741257463985321533695479587541236542983
    n = 157
    nx = nextPrime(n)
    print(n if isprime(n) else "not prime", nx)
    print(isprime(n), isprime(nx))

# test()