# Transpose of a matrix

def transpose(A):
    m = len(A)
    n = len(A[0])
    for i in range(m):
        for j in range(n): A[i][j], A[j][i] = A[j][i], A[i][j]
    return A

def transpose2(A):
    A = list(zip(*A))
    return A