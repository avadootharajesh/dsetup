'''

Disjoint Set Data Structure

Used to find whether 2 nodes are connected or not / belong to same component

'''

class DisjointSet:
    def __init__(self, n):
        self.parent = list(range(n+1))
        self.rank = [0] * (n+1)
        self.size = [1] * (n+1)
        
    def find(self, u):
        if self.parent[u] != u:
            self.parent[u] = self.find(self.parent[u])
        return self.parent[u]
    
    def union(self, u, v):
        pu = self.find(u)
        pv = self.find(v)
        if pu == pv: return
        if self.rank[pu] < self.rank[pv]:
            self.parent[pu] = pv
            self.size[pv] += self.size[pu]
        elif self.rank[pu] > self.rank[pv]:
            self.parent[pv] = pu
            self.size[pu] += self.size[pv]
        else:
            self.parent[pv] = pu
            self.rank[pu] += 1
            self.size[pu] += self.size[pv]
        return
    
    def connected(self, u, v):
        return self.find(u) == self.find(v)
    

def test():
    ds = DisjointSet(10)
    ds.union(1, 2)
    ds.union(3, 4)
    ds.union(5, 6)
    ds.union(7, 8)
    ds.union(9, 0)
    ds.union(0, 1)
    print(ds.connected(1, 9))
    print(ds.connected(1, 0))
    
    
test()
