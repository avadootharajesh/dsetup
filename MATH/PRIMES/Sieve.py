# Sieve of Eratosthenes
# O(n log log n)
# space O(n)

def sieveofprimes(n):
    
    dp = [False, False]+[True]*(n-1)
    
    i = 2
    while i*i <= n:
        if dp[i]:
            for j in range(i*i, n+1, i): dp[j] = False
        i+=1
        
    # print(dp)
    
    

    return [i for i in range(n+1) if dp[i]]


print(sieveofprimes(10000))

          
    