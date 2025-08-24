# Max Element in array <= x

def lowerBound(arr, x):
    l = 0
    r = len(arr) - 1
    ans = None
    
    if arr[r] < x: return r
    elif arr[l] > x: return None
    elif arr[l] == x: return l
    elif arr[r] == x: return r
    
    while l <= r:
        mid = (l + r) // 2
        if arr[mid] == x: return mid
        if arr[mid] < x:
            ans = mid
            l = mid + 1
        else: r = mid - 1
    return ans

def getLowerBound(arr, x):
    arr.sort()
    return lowerBound(arr, x)