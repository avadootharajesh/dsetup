class FenwickTree:
    def __init__(self, n):
        self.tree = [0] * (n + 1)
        self.n = n
        
        self.arr = [0] * n
        
    def updateAssign(self, idx, val):
        
        delta = val - self.arr[idx]
        self.arr[idx] = val
        
        idx += 1
        
        while idx <= self.n:
            self.tree[idx] += delta
            idx += idx & -idx
            
    def updatePlus(self, idx, val):
        idx += 1
        
        while idx <= self.n:
            self.tree[idx] += val
            idx += idx & -idx
            
    def presum(self, idx):
        res = 0
        idx += 1
        
        while idx > 0:
            res += self.tree[idx]
            idx -= idx & -idx
            
        return res
    
    def query(self, l, r):
        return self.presum(r) - self.presum(l - 1)
    
        
        