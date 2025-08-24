'''

Given two strings str1 and str2
Find the minimum number of insertions or deletions required to convert str1 to str2

'''

# max operations = len(str1) + len(str2)
# Empty str1 and insert all characters of str2

# but at optimal case, it is just deletions + insertions
# Find longest common subsequence of str1 and str2
# if we remove that lcs from str1, then we get the deletions
# if we remove that lcs from str2, then we get the insertions

def minOperations(str1, str2):
    
    n = len(str1); m = len(str2)
    
    prev = [0] * (m + 1); curr = [0] * (m + 1)
    
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if str1[i - 1] == str2[j - 1]: curr[j] = 1 + prev[j - 1]
            else: curr[j] = max(prev[j], curr[j - 1])
        prev = curr; curr = [0] * (m + 1)
        
    return (n - prev[m]) + (m - prev[m])