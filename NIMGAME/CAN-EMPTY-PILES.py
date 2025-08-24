'''

Given 2 piles
You have 2 options : pick 1 coin from A and 2 coins from B or pick 2 coins from A and 1 coin from B

Return true if you can empty both piles

'''

def canEmptyPiles(A, B):
    
    if (2*A-B)%3 == 0 and (2*B-A)%3 == 0 and A <= 2*B and B <= 2*A: return True
    return False