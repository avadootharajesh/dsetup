# Binary Search Algorithm

def binarySearch(arr, l, r, x):
    while l <= r:
        mid = l + (r - l) // 2
        if arr[mid] == x:
            return mid
        elif arr[mid] < x:
            l = mid + 1
        else:
            r = mid - 1
    return -1

def binarySearchRecursive(arr, l, r, x):
    if r >= l:
        mid = l + (r - l) // 2
        if arr[mid] == x:
            return mid
        elif arr[mid] > x:
            return binarySearchRecursive(arr, l, mid - 1, x)
        else:
            return binarySearchRecursive(arr, mid + 1, r, x)
    else: return -1
    

def binarySearchSelf(arr, l, r, x):
    if l>r: return -1
    mid = (l+r)//2
    if arr[mid]==x: return mid
    elif arr[l]==x: return l
    elif arr[r]==x: return r
    elif arr[mid]<x: return binarySearchSelf(arr, mid+1, r, x)
    else: return binarySearchSelf(arr, l, mid-1, x)