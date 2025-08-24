# Matrix Spiral Print

def matrixSpiralPrint(matrix):
    a = matrix
    b = []
    m = len(a)
    n = len(a[0])
    if not a: return []
    toprow = 0
    bottomrow = m-1
    leftcol = 0
    rightcol = n-1
    while len(b) < m*n:
        for i in range(leftcol, rightcol+1): b.append(a[toprow][i])
        toprow += 1
        for i in range(toprow, bottomrow+1): b.append(a[i][rightcol])
        rightcol -= 1
        if toprow <= bottomrow:
            for i in range(rightcol, leftcol-1, -1): b.append(a[bottomrow][i])
        bottomrow -= 1
        if leftcol <= rightcol:
            for i in range(bottomrow, toprow-1, -1): b.append(a[i][leftcol])
        leftcol += 1
    return b


def matrixAntiSpiralPrint(matrix):
    a = matrix
    b = []
    m = len(a)
    n = len(a[0])
    if not a: return []
    toprow = 0
    bottomrow = m-1
    leftcol = 0
    rightcol = n-1
    while len(b) < m*n:
        for i in range(rightcol, leftcol-1, -1): b.append(a[toprow][i])
        toprow += 1
        for i in range(toprow, bottomrow+1): b.append(a[i][rightcol])
        rightcol -= 1
        if toprow <= bottomrow:
            for i in range(rightcol, leftcol-1, -1): b.append(a[bottomrow][i])
        bottomrow -= 1
        if leftcol <= rightcol:
            for i in range(bottomrow, toprow-1, -1): b.append(a[i][leftcol])
        leftcol += 1
    return b