# Min Heap

class MinHeap:
    def __init__(self, array = []):
        self.heap = array
        
        self.parent = lambda i: (i - 1) // 2
        self.left = lambda i: 2 * i + 1
        self.right = lambda i: 2 * i + 2
        
        self.heapsize = 0
        self.size = lambda: self.heapsize
        
        self.peek = lambda: None if self.heapsize == 0 else self.heap[0]
        self.getmin = lambda: self.peek()
        
        self.push = lambda k: self.insert(k)
        self.pop = lambda: self.extractMin()
        self.remove = lambda k: self.deleteKey(k)
        self.isempty = lambda: not self.size()

    def insert(self, k):
        
        self.heap.append(k)
        self.heapsize += 1
        
        self.heapifyUp(self.heapsize - 1)
            
    def heapifyUp(self, i):
        
        while i>0 and self.heap[self.parent(i)] > self.heap[i]:
            self.heap[i], self.heap[self.parent(i)] = self.heap[self.parent(i)], self.heap[i]
            i = self.parent(i)
    
    def extractMin(self):
        if self.heapsize == 0: return None
        
        elif self.heapsize == 1:
            self.heapsize -= 1
            return self.heap.pop()
        
        root = self.heap[0]
        self.heap[0] = self.heap.pop()
        self.heapsize -= 1
        
        self.heapifyDown()
        
        return root
    
    def heapifyDown(self):
        i = 0
        
        while self.left(i) < self.heapsize:
            j = self.left(i)
            if self.right(i) < self.heapsize and self.heap[self.right(i)] < self.heap[j]: j = self.right(i)
            
            if self.heap[i] < self.heap[j]: break
            self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
            i = j
            
    

    def heapify(self, arr):
        
        store = self.heap
        self.heap = arr
        self.heapsize = len(arr)
        
        i = self.heapsize - 1
        while i>=0 and self.heap[i] < self.heap[self.parent(i)]:
            self.heap[i], self.heap[self.parent(i)] = self.heap[self.parent(i)], self.heap[i]
            i = self.parent(i)
    
        ret = self.heap
        self.heap = store
        self.heapsize = len(store)
        return ret
    
    def search(self, k):
        
        try: return self.heap.index(k)
        except: return -1
    
    def deleteKey(self, k):
        
        index = self.search(k)
        if index == -1: return None
        
        self.heap[index] = self.heap.pop()
        self.heapsize -= 1
        
        self.heapifyDown()
        self.heapifyUp(index)
        
        return self.heap
    
    def delete(self, i):
        
        key = None
        try: key = self.heap[i]
        except: return None
        
        self.deleteKey(key)
        return key
    
    def pushpop(self, k):
        
        self.insert(k)
        return self.extractMin()
    
    def poppush(self, k):
        
        element = self.extractMin()
        self.insert(k)
        return element
    
    
        
            
        