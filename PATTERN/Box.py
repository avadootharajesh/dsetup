# Filled Square Box

def square(n):
    for i in range(n): print('*' * n)

def rectangle(n, m):
    for i in range(n): print('*' * m)
    
def outlinedSquare(n):
    print('*' * n)
    for i in range(n - 2): print('*' + ' ' * (n - 2) + '*')
    print('*' * n)

def outlinedRectangle(n, m):
    print('*' * m)
    for i in range(n - 2): print('*' + ' ' * (m - 2) + '*')
    print('*' * m)