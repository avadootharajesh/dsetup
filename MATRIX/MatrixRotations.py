# Matrix rotated 90 degrees clockwise

def rotate90Clockwise(A):
    A = list(zip(*A))
    A = [i.reverse() for i in A]
    return A

def rotate90AntiClockwise(A):
    A = [list(i) for i in zip(*A)]
    A.reverse()
    return A

def rotate180Clockwise(A):
    A = [i[::-1] for i in A]
    A.reverse()
    return A

def rotate180AntiClockwise(A):
    A.reverse()
    A = [i[::-1] for i in A]
    return A

def rotate270Clockwise(A):
    A = rotate180Clockwise(A)
    A = rotate90Clockwise(A)
    return A

def rotate270AntiClockwise(A):
    A = rotate180AntiClockwise(A)
    A = rotate90AntiClockwise(A)
    return A