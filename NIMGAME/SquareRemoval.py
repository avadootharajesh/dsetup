def looseorwin(nmax, testcases):
    dp = [False]*(nmax+1)
    dp[1] = True
    for i in range(2, nmax+1):
        for j in range(1, int(i**0.5)+1):
            if dp[i-j*j] == False:
                dp[i] = True
                break
    res = [dp[i] for i in testcases]
    return res