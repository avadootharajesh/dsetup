'''

Merge Accounts

Problem :
 => Given : list of account where account[i] = [name, email1, email2, ...]
 => step : merge accounts with same email
 => return : list of merged accounts
 
 => Using DSU

'''

from collections import defaultdict as dd


def mergeAccounts(accounts):
    n = len(accounts)
    parent = [i for i in range(n+1)]
    rank = [0] * (n+1)
    
    def find(u):
        if parent[u] != u:
            parent[u] = find(parent[u])
        return parent[u]
    
    def union(u, v):
        pu = find(u)
        pv = find(v)
        if pu == pv: return
        if rank[pu] < rank[pv]: parent[pu] = pv
        elif rank[pu] > rank[pv]: parent[pv] = pu
        else:
            parent[pv] = pu
            rank[pu] += 1
        return
    
    m = dd(list)
    for i in range(n):
        for j in range(1, len(accounts[i])):
            if accounts[i][j] in m: union(i, m[accounts[i][j]])
            else: m[accounts[i][j]] = i
    
    merged = [[] for _ in range(n)]
    for i in range(n): merged[find(i)].append(accounts[i])
    
    ans = []
    for i in range(n):
        if not merged[i]: continue
        t = [accounts[i][0]]
        merged[i].sort()
        t.extend(merged[i])
        ans.append(t)
    
    return ans