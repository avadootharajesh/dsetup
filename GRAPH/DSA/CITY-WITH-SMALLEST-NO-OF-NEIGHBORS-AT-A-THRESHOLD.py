'''

City with the Smallest Number of Neighbors at a Threshold Distance

Problem :
 => Given edges [ (u, v, threshold) ], find the city with the smallest number of neighbors with atmost threshold distance.
 => If no such city exists, return -1.
 => If more than 1 cities exist, return the city with the highest ID.
 
 Example :
      3         4
 0   ---   1   ---   3
          1|        1|
                2
Threshold = 4

city -> nodes ( under the threshold distance )
0 -> 1, 2
1 -> 0, 2
2 -> 0, 1, 3
3 -> 1, 2


Using Floyd Warshall Algorithm
Available in ../GENERAL TOPICS/FLOYD-WARSHALL.py

'''

from collections import deque as dq
from collections import defaultdict as dd


def findCity(n, edges, distanceThreshold):
    
    graph = [[1e9] * n for _ in range(n)]
    for i in range(n): graph[i][i] = 0
    for i, j, w in edges: graph[i][j] = w
    
    for via in range(n):
        for i in range(n):
            for j in range(n):
                if graph[i][via] == 1e9 or graph[via][j] == 1e9: continue
                graph[i][j] = min(graph[i][j], graph[i][via]+graph[via][j])
    
    cityno = -1
    citycount = n
    for city in range(n):
        count = sum(1 if graph[city][j] else 0 for j in range(n))
        if count <= citycount:
            citycount = count
            cityno = city
    
    
    return cityno, citycount
    
    