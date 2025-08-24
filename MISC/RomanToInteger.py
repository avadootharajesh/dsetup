# Roman to Integer

def romanToInt(s):
    checkmap = [
        (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
        (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
        (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
    ]
    numberlist = [ 1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1 ]
    romanlist = [ 'M', 'CM', 'D', 'CD', 'C', 'XC', 'L', 'XL', 'X', 'IX', 'V', 'IV', 'I' ]
    romanprelist = [ 'CM', 'CD', 'XC', 'XL', 'IX', 'IV' ]
    ans = 0
    i = 0
    j = len(s) - 1
    while i < j:
        curr = s[i:i+2]
        actualcurr = s[i]
        if curr in romanprelist:
            ans += numberlist[romanlist.index(curr)]
            i += 2
        else:
            ans += numberlist[romanlist.index(actualcurr)]
            i += 1
    if i == j: ans += numberlist[romanlist.index(s[i])]
    return ans