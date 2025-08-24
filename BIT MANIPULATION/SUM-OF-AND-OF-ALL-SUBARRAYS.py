'''

Sum of AND of all subarrays

'''

def sumofand(arr, n):
    isset = lambda x, i: x&(1<<i)
    res = 0
    
    for i in range(31):
        cnt = 0
        for j in range(n):
            if isset(arr[j], i): cnt += 1
            elif cnt: res += (cnt*(cnt+1)//2)*(1<<i); cnt = 0;
        if cnt: res += (cnt*(cnt+1)//2)*(1<<i)
    
    return res