from collections import defaultdict as dd

class Node:
    def __init__(self):
        self.children = dd(Node)
        self.prefixCount = 0
        self.endsWithCount = 0
        
        self.get = lambda c: self.children[c]
        self.contains = lambda c: c in self.children
        
    def put(self, key, node):
        self.children[key] = node
    
    def incrementPrefixCount(self):
        self.prefixCount += 1
        
    def incrementEndsWithCount(self):
        self.endsWithCount += 1
        
    def decrementPrefixCount(self):
        self.prefixCount -= 1
        
    def decrementEndsWithCount(self):
        self.endsWithCount -= 1
        
    def getOrDefault(self, key):
        if key in self.children:
            return self.children[key]
        else:
            self.children[key] = Node()
            return self.children[key]
        
        
        
class Trie:
    def __init__(self):
        self.root = Node()
        
    def insert(self, word):
        
        root = self.root
        for char in word:
            root = root.getOrDefault(char)
            root.incrementPrefixCount()
        root.incrementEndsWithCount()
        
    def search(self, word):
        root = self.root
        
        for char in word:
            if char not in root.children:
                return False
            root = root.children[char]
        return True
    
    def countWordsEqualTo(self, word):
        root = self.root
        
        for i in word:
            if i not in root.children:
                return 0
            root = root.children[i]
        return root.endsWithCount
    
    def countWordsStartingWith(self, prefix):
        root = self.root
        
        for i in prefix:
            if i not in root.children:
                return 0
            root = root.children[i]
        return root.prefixCount
    
    def erase(self, word):
        root = self.root
        for char in word:
            root = root.children[char]
            root.decrementPrefixCount()
        root.decrementEndsWithCount()