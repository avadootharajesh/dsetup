class Node:
    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None
        self.freq = 1
        
class DLL:
    
    def __init__(self):
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        
        self.isempty = lambda : self.head.next == self.tail
        
    def remove(self, node):
        
        node.prev.next = node.next
        node.next.prev = node.prev
        
    def insert(self, node):
        
        node.next = self.tail
        node.prev = self.tail.prev
        node.prev.next = node
        node.next.prev = node
        
        
        
class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}
        self.freq = {}
        self.minFreq = 0
        
        self.currsize = 0
        self.isempty = lambda : self.currsize == 0
        self.isfull = lambda : self.currsize == self.capacity
        
    def update(self, node):
        
        self.freq[node.freq].remove(node)
        node.freq += 1
        if node.freq not in self.freq:
            self.freq[node.freq] = DLL()
        self.freq[node.freq].insert(node)
        if self.freq[self.minFreq].isempty():
            del self.freq[self.minFreq]
            self.minFreq += 1
        
        
    def insert(self, node):
        pass
    
    def remove(self, node):
        pass
    
    def get(self, key):
        if key in self.cache:
            self.update(self.cache[key])
            return self.cache[key].value
        return -1
    
    def put(self, key, value):
        if self.capacity == 0: return
        if key in self.cache:
            self.cache[key].value = value
            self.update(self.cache[key]) # configure based on probelm : if key with new value, add it as new, or prev freq + 1, just update
        else:
            if self.currsize == self.capacity:
                pass