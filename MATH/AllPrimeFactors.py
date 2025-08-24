#  all prime factors ( n )

def primefactors(i):
    res = set()
    if i%2 == 0: res.add(2)
    while i%2 == 0: i = i//2
    if i%3 == 0: res.add(3)
    while i%3 == 0: i = i//3
    
    # for j in range(5, int(i**0.5)+1, 6):
    #     if i%j == 0: res.add(j)
    #     while i%j == 0: i = i//j
    #     if i%(j+2) == 0: res.add(j+2)
    #     while i%(j+2) == 0: i = i//(j+2)
        
    # other way
    j = 5
    while j*j <= i:
        if i%j == 0: res.add(j)
        while i%j == 0: i = i//j
        j += 2
        if i%j == 0: res.add(j)
        while i%j == 0: i = i//j
        j += 4
        
    if i > 1: res.add(i)
    
    
    return res

print(list(primefactors(int(input()))))