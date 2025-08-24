'''

Minimum Multiplications to Reach the End

Given : start, end, array of numbers for multiplication
Problem : 
 => if product = start * arr[i]
 => step : product = product * arr[i]
 => find minimum number of multiplication steps to reach end from start
Return : minimum number of multiplication steps

'''

from collections import deque as dq
import heapq as hq

def minMultiplications(start, end, arr):
    mod = 100000
    n = len(arr)
    dist = [float('inf')] * (mod+1)
    dist[start] = 0
    q = dq([(start, 0)])
    
    while q:
        node, d = q.popleft()
        for i in dist:
            prod = (node * i) % mod
            if prod == end: return d + 1
            if dist[prod] > d + 1:
                dist[prod] = d + 1
                q.append((prod, d + 1))
    return -1
    