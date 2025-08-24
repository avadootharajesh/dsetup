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
    
    if n>1: maxprime = n
    return maxprime