# Minimum element in array >= x

def upperBound(arr, x):
    l = 0
    r = len(arr) - 1
    res = None
    
    if arr[r] < x: return None
    elif arr[l] > x: return l
    elif arr[l] == x: return l
    elif arr[r] == x: return r
    
    while l <= r:
        mid = (l + r) // 2
        if arr[mid] == x: return mid
        if arr[mid] > x:
            res = mid
            r = mid - 1
        else: l = mid + 1
    return res

def getUpperBound(arr, x):
    arr.sort()
    return upperBound(arr, x)
