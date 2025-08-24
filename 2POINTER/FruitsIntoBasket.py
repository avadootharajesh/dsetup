'''

Given an array of integers representing the type of fruits
You only have two baskets, and each basket can carry any quantity of fruit, but only 1 type of fruit per basket

Return the maximum number of fruits you can put in the baskets

'''

def fruitsIntoBaskets(fruits):
    
    n = len(fruits)
    
    left = 0
    right = 0
    maxFruits = 0
    basket = {}
    
    while right < n:
        if fruits[right] not in basket:
            basket[fruits[right]] = 1
        else:
            basket[fruits[right]] += 1
        
        while len(basket) > 2:
            basket[fruits[left]] -= 1
            if basket[fruits[left]] == 0:
                del basket[fruits[left]]
            left += 1
        
        maxFruits = max(maxFruits, right - left + 1)
        right += 1
    
    return maxFruits

def test():
    
    arr = [2, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4]
    
    print(fruitsIntoBaskets(arr))
    
test()