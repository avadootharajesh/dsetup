class MaxSegmentTree: # for range max
    def __init__(self, n, arr):
        self.seg = [0] * (4*n)
        
        self.build(0, 0, n-1, arr) # ( idx -> only for seg, left -> for arr, right -> for arr, arr -> array of values )
    
    def build(self, idx, left, right, arr):
        if left == right:
            self.seg[idx] = arr[left]
        else:
            mid = (left + right) // 2
            self.build(2*idx + 1, left, mid, arr)
            self.build(2*idx + 2, mid + 1, right, arr)
            self.seg[idx] = max(self.seg[2*idx + 1], self.seg[2*idx + 2])
        
    def query(self, idx, left, right, l, r):
        if l > right or r < left:
            return float('-inf')
        if l <= left and right <= r:
            return self.seg[idx]
        mid = (left + right) // 2
        return max(self.query(2*idx + 1, left, mid, l, min(mid, r)), self.query(2*idx + 2, mid + 1, right, max(l, mid + 1), r))
    
    def update(self, idx, left, right, i, val):
        if left == right:
            self.seg[idx] = val
        else:
            mid = (left + right) // 2
            if i <= mid:
                self.update(2*idx + 1, left, mid, i, val)
            else:
                self.update(2*idx + 2, mid + 1, right, i, val)
            self.seg[idx] = max(self.seg[2*idx + 1], self.seg[2*idx + 2])

class SumSegmentTree: # for range sum
    def __init__(self, arr, n):
        self.arr = arr
        self.seg = [0] * (4*n)
        
        self.build(0, 0, n-1)
        
        self.lazy = [0] * (4*n) # lazy propagation for range update
        
    def build(self, idx, left, right):
        if left == right:
            self.seg[idx] = self.arr[left]
        else:
            mid = (left + right) // 2
            self.build(2*idx + 1, left, mid)
            self.build(2*idx + 2, mid + 1, right)
            self.seg[idx] = self.seg[2*idx + 1] + self.seg[2*idx + 2]
    
    def pointUpdate(self, idx, left, right, i, val):
        if left == right:
            self.seg[idx] += val
        else:
            mid = (left + right) // 2
            if i <= mid:
                self.pointUpdate(2*idx + 1, left, mid, i, val)
            else:
                self.pointUpdate(2*idx + 2, mid + 1, right, i, val)
            self.seg[idx] = self.seg[2*idx + 1] + self.seg[2*idx + 2]
        
    def rangeSumQueryPointUpdate(self, idx, left, right, l, r):
        if l > right or r < left:
            return 0
        if l <= left and right <= r:
            return self.seg[idx]
        mid = (left + right) // 2
        leftsum = self.rangeSumQueryPointUpdate(2*idx + 1, left, mid, l, r)
        rightsum = self.rangeSumQueryPointUpdate(2*idx + 2, mid + 1, right, l, r)
        return leftsum + rightsum
    
    def rangeUpdateLazy(self, idx, left, right, l, r, val):
        if self.lazy[idx] != 0:
            self.seg[idx] += (right - left + 1) * self.lazy[idx]
            if left != right:
                self.lazy[2*idx + 1] += self.lazy[idx]
                self.lazy[2*idx + 2] += self.lazy[idx]
            self.lazy[idx] = 0
            
        if l > right or r < left:
            return
        
        if l <= left and right <= r:
            self.seg[idx] += (right - left + 1) * val
            if left != right:
                self.lazy[2*idx + 1] += val
                self.lazy[2*idx + 2] += val
            return
        
        mid = (left + right) // 2
        self.rangeUpdateLazy(2*idx + 1, left, mid, l, min(mid, r), val)
        self.rangeUpdateLazy(2*idx + 2, mid + 1, right, max(l, mid + 1), r, val)
        self.seg[idx] = self.seg[2*idx + 1] + self.seg[2*idx + 2]
        
    def rangeSumLazyQuery(self, idx, left, right, l, r):
        if self.lazy[idx] != 0:
            self.seg[idx] += (right - left + 1) * self.lazy[idx]
            if left != right:
                self.lazy[2*idx + 1] += self.lazy[idx]
                self.lazy[2*idx + 2] += self.lazy[idx]
            self.lazy[idx] = 0
            
        if l > right or r < left:
            return 0
        
        if l <= left and right <= r:
            return self.seg[idx]
        
        mid = (left + right) // 2
        leftsum = self.rangeSumLazyQuery(2*idx + 1, left, mid, l, r)
        rightsum = self.rangeSumLazyQuery(2*idx + 2, mid + 1, right, l, r)
        return leftsum + rightsum
