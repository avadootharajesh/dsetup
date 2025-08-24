# Frequency Sort Algorithm

def frequencySort(arr):
    n = len(arr)
    arrMin, arrMax = min(arr), max(arr)
    freq = [0] * (arrMax - arrMin + 1)
    for i in range(n): freq[arr[i] - arrMin] += 1
    k = 0
    for i, j in enumerate(freq):
        while j > 0:
            arr[k] = arrMin + i
            j -= 1
            k += 1
    return arr

a = [2, 5, 2, 8, 5, 6, 8, 8]
print(frequencySort(a))