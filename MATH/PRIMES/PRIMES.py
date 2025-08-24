# smallest prime factor ( n )

def spf(n):
    if n<=1: return -1
    if n%2==0: return 2
    if n%3==0: return 3
    i = 5
    while i*i <= n:
        if n%i==0: return i
        if n%(i+2)==0: return i+2
        i+=6
    
    return n
    # time complexity: O( sqrt(n) )
    
# largest prime factor ( n )

def lpf(n):
    maxprime = -1
    
    while n%2==0:
        maxprime = 2
        n = n//2
    while n%3==0:
        maxprime = 3
        n = n//3
    i = 5
    while i*i <= n:
        while n%i==0:
            maxprime = i
            n = n//i
        while n%(i+2)==0:
            maxprime = i+2
            n = n//(i+2)
        i += 6
    
    if n>4: maxprime = n
    return maxprime


# is prime ( n )

def isprime(n):
    
    def basicPrimeCheck(n):
        if n<=1: return False
        if n<=3: return True
        if n%2==0 or n%3==0: return False
        for i in range(5, int(n**0.5)+1, 6):
            if n%i == 0 or n%(i+2) == 0: return False
        return True

    def millerrabin(n, bases):
        
        def initialcheck():
            for i in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]:
                if n % i == 0:
                    return False
            return True
        
        if not initialcheck(): return False
        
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
                if p==1: return True
                if p==n-1: return False
            return True
        
        for i in bases:
            if n%i==0: return False
            elif iscomposite(i): return False
            
        return True
    
    
    
    if n<=1000000000000: # 10**12
        return basicPrimeCheck(n)
    else:
        bases = []
        if n<2**64: bases = [2, 325, 9375, 28178, 450775, 9780504, 1795265022] # n<10**18
        elif n<2**128: bases = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37] # n<10**36
        elif n<2**256: bases = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 47, 53, 59, 67, 71, 73, 79, 97, 103, 127]
        elif n<2**512: bases = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 47, 53, 59, 67, 71, 73, 79, 97, 103, 127, 131, 137]
        elif n<2**1024: bases = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 47, 53, 59, 67, 71, 73, 79, 97, 103, 127, 131, 137, 139, 149, 157]
        
        return millerrabin(n, bases)
    
    
# sieve of primes

def sieveofprimes(n):
    
    dp = [False, False]+[True]*(n-1)
    
    i = 2
    while i*i <= n:
        if dp[i]:
            j = i*i
            while j<=n:
                dp[i] = False
                j+=i
        i+=1
    
    

    return [i for i in range(n+1) if dp[i]]