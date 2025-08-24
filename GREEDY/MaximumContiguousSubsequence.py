# Find the length of the maximum contiguous subsequence in an array
# Contiguous means adjacent elements in the array : contiguous subsequence = arr[i]+1 == arr[i+1]

def max_contiguous_subsequence(arr):
    n = len(arr)
    if n == 0: return 0
    elif n == 1: return 1
    elif n==2:
        if arr[0]+1==arr[1]: return 2
        elif arr[1]+1==arr[0]: return 2
        else: return 1
    else:
        s = set(arr)
        ans = 0
        for i in s:
            if i-1 not in s:
                j = i
                while j in s: j += 1
                ans = max(ans, j-i)
        return ans