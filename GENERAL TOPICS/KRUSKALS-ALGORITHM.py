'''

Kruskal's Algorithm

Problem : 
 => Find minimum spanning tree of a given weighted, undirected graph

'''


def kruskals(n, edges):
    # edges : [(src, dest, weight), ...]
    
    edges.sort(key=lambda x: x[2]) # sort edges by weight
    
    parent = [i for i in range(n+1)]
    rank = [0] * (n+1)
    
    def find(u):
        if parent[u] != u: parent[u] = find(parent, parent[u])
        return parent[u]
    
    def union(u, v):
        pu = find(parent, u)
        pv = find(parent, v)
        if pu == pv: return
        if rank[pu] < rank[pv]: parent[pu] = pv
        elif rank[pu] > rank[pv]: parent[pv] = pu
        else:
            parent[pv] = pu
            rank[pu] += 1 
        return
    
    belongstosameset = lambda u, v: find(u) == find(v)
    
    mst = []
    mstcost = 0
    
    for u, v, w in edges:
        if not belongstosameset(u, v):
            mst.append((u, v))
            mstcost += w
            union(u, v)
    
    return mst, mstcost
    
    
    