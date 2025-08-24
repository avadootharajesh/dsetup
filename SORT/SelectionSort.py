# Selection Sort Algorithm

def selectionSort(arr):
    for i in range(len(arr)):
        min_idx = i
        for j in range(i+1, len(arr)):
            if arr[min_idx] > arr[j]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

def selectionSort2(arr):
    n = len(arr)
    for i in range(n-1, 0, -1):
        minIdx = 0
        for j in range(1, i+1):
            if arr[j] < arr[minIdx]:
                minIdx = j
        arr[i], arr[minIdx] = arr[minIdx], arr[i]
    return arr

def selectionSort3(arr):
    n = len(arr)
    for i in range(n-1):
        minIdx = i
        for j in range(i+1, n):
            if arr[j] < arr[minIdx]:
                minIdx = j
        arr[i], arr[minIdx] = arr[minIdx], arr[i]
    return arr

def selectionSort4(arr):
    n = len(arr)
    for i in range(n-1, 0, -1):
        maxIdx = 0
        for j in range(1, i+1):
            if arr[j] > arr[minIdx]:
                minIdx = j
        arr[i], arr[maxIdx] = arr[maxIdx], arr[i]
    return arr
    # This selection sort algorithm sorts in ascending order