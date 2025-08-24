# Simple alphabet triangle of length n

def alphabet(n):
    # Example
    # A
    # B B
    # C C C
    for i in range(n): print((chr(65 + i)+' ') * (i + 1))

def reversealphabet(n):
    # Example
    # C C C
    # B B
    # A
    for i in range(n - 1, -1, -1): print((chr(65 + i)+' ') * (i + 1))

def alphabetpyramid90degclckturned(n):
    # Example
    # A
    # B B
    # C C C
    # D D D D
    # E E E E E
    # D D D D
    # C C C
    # B B
    # A
    for i in range(n): print((chr(65 + i)+' ') * (i + 1))
    for i in range(n - 2, -1, -1): print((chr(65 + i)+' ') * (i + 1))

def alphabetpyramid(n):
    # Example
    #      A
    #     B B
    #    C C C
    #   D D D D
    #  E E E E E
    for i in range(n): print(' ' * (n - i - 1) + (chr(65 + i)+' ') * (i + 1))
    
def invertedpyramid(n):
    # Example
    # E E E E E
    #  D D D D
    #   C C C
    #    B B
    #     A
    for i in range(n - 1, -1, -1): print(' ' * (n - i - 1) + (chr(65 + i)+' ') * (i + 1))
    
def fullpyramid(n):
    # Example
    #      A
    #    B B B
    #  C C C C C
    for i in range(n):
        print(' ' * (2*(n - i - 1)) + (chr(65 + i)+' ') * (2 * i + 1))

def hollowdiamond(n):
    # Example
    #      A
    #    B   B
    #  C       C
    #    B   B
    #      A
    if n==1: print('A')
    print(' '*(2*(n-1))+'A')
    space = 3
    for i in range(1, n-1):
        print(' ' * (2*(n - i - 1)) + chr(65+i) + ' ' * space + chr(65+i))
        space += 4
    print(chr(65+n-1) + ' ' * space + chr(65+n-1))
    space -= 4
    for i in range(n-2, 0, -1):
        print(' ' * (2*(n - i - 1)) + chr(65+i) + ' ' * space + chr(65+i))
        space -= 4
    print(' '*(2*(n-1))+'A')
    
def hollowrightangle(n):
    # Example
    # A
    # B B
    # C   C
    # D     D
    # E       E
    # F F F F F F
    if n==1: print('A')
    else:
        print('A')
        for i in range(1, n-1): print(chr(65+i) + ' '*(2*i-1) + chr(65+i))
        print(' '.join([chr(65+n-1)]*n))

def increasingrightangle(n):
    # Example
    # A
    # A B
    # A B C
    # A B C D
    for i in range(n): print(' '.join(chr(65 + j) for j in range(i + 1)))

def decreasingrightangle(n):
    for i in range(n - 1, -1, -1): print(' '.join(chr(65 + j) for j in range(i + 1)))
    
    
def increasingsquare(n):
    start = 65
    for i in range(n):
        for j in range(n):
            print(chr(start), end = ' ')
            start += 1
            if start > 65+25: start = 65
        print()
        
def verticaltraversal(n):
    for i in range(n): print(chr(65+i))
    
    

