class Node:
    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None
        
class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        
        self.cache = {}
        
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        
        self.currsize = 0
        self.isempty = lambda : self.currsize == 0
        self.isfull = lambda : self.currsize == self.capacity
        
    def insert(self, node):
        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev.next = node
        self.tail.prev = node
        self.currsize += 1
        
    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        self.currsize -= 1
        
    def get(self, key):
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.insert(node)
            return node.value
        return -1
    
    def put(self, key, value):
        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self.remove(node)
            self.insert(node)
        else:
            node = Node(key, value)
            self.cache[key] = node
            self.insert(node)
            if self.isfull():
                del self.cache[self.head.next.key]
                self.remove(self.head.next)
        
        # Your LRUCache object will be instantiated and called as such:
        # obj = LRUCache(capacity)
        # param_1 = obj.get(key)
        # obj.put(key,value)
    
    
    

# Ordered dictionary implementation

from collections import OrderedDict as od


class LRUCache:
    
    def __init__(self):
        self.cache = od()
        self.capacity = 0
        self.currsize = 0
        
    def get(self, key):
        if key in self.cache:
            self.cache.move_to_end(key)
            return self.cache[key]
        return -1
    
    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        self.currsize += 1
        if self.currsize > self.capacity:
            self.cache.popitem(last=False)
            self.currsize -= 1
            
    def getrecent(self):
        
        item = self.cache.items()[ 0 ]
        
        return item


    