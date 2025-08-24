# Determinant of a matrix

def determinant(A):
    n = len(A)
    if n == 1: return A[0][0]
    elif n == 2: return A[0][0] * A[1][1] - A[0][1] * A[1][0]
    det = 0
    for i in range(n):
        submatrix = [r[:i]+r[i+1:] for r in A[1:]]
        det += (-1)**i * A[0][i] * determinant(submatrix)
    return det