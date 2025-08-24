# Trapping Rain Water

def trap(arr):
    n = len(arr)
    left = 1
    right = n-2
    leftmax = arr[left-1]
    rightmax = arr[right+1]
    res = 0
    
    while left <= right:
        if rightmax <= leftmax:
            res += max(0, rightmax - arr[right])
            rightmax = max(rightmax, arr[right])
            right -= 1
        else:
            res += max(0, leftmax - arr[left])
            leftmax = max(leftmax, arr[left])
            left += 1
    return res