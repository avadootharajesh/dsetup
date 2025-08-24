# Merge Sort Algorithm

def mergeSort(arr, l, r):
    if l < r:
        mid = (l + r) // 2
        mergeSort(arr, l, mid)
        mergeSort(arr, mid + 1, r)
        merge(arr, l, mid, r)
    return arr

def merge(arr, l, mid, r):
    n1 = mid - l + 1
    n2 = r - mid
    L = [0] * n1
    R = [0] * n2
    for i in range(n1):
        L[i] = arr[l + i]
    for j in range(n2):
        R[j] = arr[mid + 1 + j]
    i = 0
    j = 0
    k = l
    while i < n1 and j < n2:
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        k += 1
    while i < n1:
        arr[k] = L[i]
        i += 1
        k += 1
    while j < n2:
        arr[k] = R[j]
        j += 1
        k += 1
    return arr

def merge2(arr, l, m, r):
    i = l
    j = m + 1
    k = l
    while i <= m and j <= r:
        if arr[i] <= arr[j]:
            k += 1
            arr[k] = arr[i]
            i += 1
        else:
            k += 1
            arr[k] = arr[j]
            j += 1
    while i <= m:
        k += 1
        arr[k] = arr[i]
        i += 1
    while j <= r:
        k += 1
        arr[k] = arr[j]
        j += 1
    return arr