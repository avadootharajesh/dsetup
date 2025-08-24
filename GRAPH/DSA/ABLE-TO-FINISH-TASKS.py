from collections import defaultdict as dd

'''

Given a list of prerequisites, check if it is possible to finish all tasks.

A prerequisite pair [a, b] means that you have to finish task a before you can start task b.

The input is a list of prerequisite pairs. You can finish a task that doesn't have any prerequisite to it.
And the input contains number of nodes in graph and length of prerequisite pairs.

'''

def isPossible(n, p, prerequisites):
    
    graph = dd(list)
    
    for u, v in prerequisites: graph[u].append(v)
    
    indegree = [0] * n
    for u, v in prerequisites: indegree[v] += 1
    
    q = []
    for i in range(n):
        if indegree[i] == 0: q.append(i)
    
    count = 0
    while q:
        node = q.pop(0)
        count += 1
        for v in graph[node]:
            indegree[v] -= 1
            if indegree[v] == 0:
                q.append(v)
    
    return count == n


'''

What if the pair was given as [b, a]?
That means, a must be finished before b.

If possible : return all solutions
Else : return empty array

'''

def ispossible(n, p, prerequisites):
    
    graph = dd(list)
    for u, v in prerequisites: graph[v].append(u)
    
    indegree = [0] * n
    for u, v in prerequisites: indegree[u] += 1
    
    q = [i for i in range(n) if indegree[i] == 0]
    topo = []
    
    while q:
        node = q.pop(0)
        topo.append(node)
        for v in graph[node]:
            indegree[v] -= 1
            if indegree[v] == 0:
                q.append(v)
    
    return topo if len(topo) == n else []