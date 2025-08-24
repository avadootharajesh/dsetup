# Matrix Product

def matrixProduct(A, B):
    if len(A[0]) != len(B): return Exception("Matrix multiplication not possible")

    m = len(A)
    n = len(A[0])
    p = len(B)
    q = len(B[0])
    C = [[0 for _ in range(q)] for _ in range(m)]

    for i in range(m):
        for j in range(q):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]

    return C