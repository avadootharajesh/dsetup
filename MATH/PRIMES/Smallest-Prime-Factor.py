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