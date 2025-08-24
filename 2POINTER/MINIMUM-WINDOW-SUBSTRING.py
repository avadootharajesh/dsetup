'''

Given a string S and a string T, find the minimum window in S which will contain all the characters in T in complexity O(n).

Example:

Input: S = "ADOBECODEBANC", T = "ABC"
Output: "BANC"
Note:

If there is no such window in S that covers all characters in T, return the empty string "".
If there is such window, you are guaranteed that there will always be only one unique minimum window in S.

'''


from collections import Counter as cc




def minWindowBS(s, t):
    n = len(s)
    m = len(t)
    
    if n < m: return "-1"
    
    counter = {}
    distinct = 0
    
    start = -1
    minlen = float('inf')
    
    for i in range(m):
        if t[i] not in counter:
            distinct = distinct + 1
            counter[t[i]] = 0
        
        counter[t[i]] += 1
        
        
    def isvalid(mid):
        
        copy = counter.copy()
        
        currcount = 0
        start = -1
        
        for i in range(n):
            if s[i] in copy:
                copy[s[i]] -= 1
                if copy[s[i]] == 0:
                    currcount += 1
            if i >= mid and s[i - mid] in copy:
                    copy[s[i - mid]] += 1
                    if copy[s[i - mid]] == 1:
                        currcount -= 1
                        
            if i >= mid - 1 and currcount == distinct:
                start = i - mid + 1
                return True, start
        
        return False, start
        
    low = m
    high = n
    
    while low <= high:
        mid = low + (high - low) // 2
        valid, i = isvalid(mid)
        
        if valid:
            if mid < minlen:
                start = i
                minlen = mid
            high = mid - 1
        else:
            low = mid + 1
        
    
    if start == -1: return "-1"
    print(start, minlen)
    
    return s[start:start + minlen]


# Using Sliding Window


def minWindow(s, t):
    n = len(s)
    m = len(t)
    
    if n < m: return "-1"
    
    counter = cc(t)
    
    left = 0
    right = 0
    
    minlen = float('inf')
    start = -1
    count = 0
    
    while right < n:
        if s[right] in counter:
            counter[s[right]] -= 1
            if counter[s[right]] >= 0:
                count += 1
        
        while count == m:
            if right - left + 1 < minlen:
                minlen = right - left + 1
                start = left
            
            if s[left] in counter:
                counter[s[left]] += 1
                if counter[s[left]] > 0:
                    count -= 1
            
            left += 1
        right += 1
    
    if start == -1: return "-1"
    return s[start:start + minlen]


print(minWindow("ADOBECODEBANC", "ABC"))
    
        
        
        