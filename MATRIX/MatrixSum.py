# Matrix Sum

def matrixSum(arr):
    ans = sum(sum(i) for i in arr)
    return ans

def matrixSum(A, B):
    m = len(A)
    n = len(A[0])
    for i in range(m):
        for j in range(n): A[i][j] += B[i][j]
    return A