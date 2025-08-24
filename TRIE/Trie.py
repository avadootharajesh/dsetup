from collections import defaultdict as dd
class Node:
    def __init__(self):
        self.children = {}
        self.end = False
            

        
class Trie:
    def __init__(self):
        self.root = Node()
        
    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children: node.children[char] = Node()
            node = node.children[char]
        node.end = True
        
    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.end
    
    def startsWith(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True
    
    def delete(self, word):
        
        def _delete(node, word, index, n):
            if not node: return False
            if index == n:
                if not node.end: return False # word not found
                node.end = False
                return len(node.children) == 0
            char = word[index]
            if char not in node.children: return False
            should_delete_current_node = _delete(node.children[char], word, index + 1)
            if should_delete_current_node:
                del node.children[char]
                return len(node.children) == 0
            return False
        
        _delete(self.root, word, 0, len(word))
        
    def wordswithprefix(self, prefix):
        res = []
        node = self.search(prefix)
        
        def collect(node, prefix):
            if not node: return
            if node.end: res.append(prefix)
            for char in node.children: collect(node.children[char], prefix + char)
        
        if node: collect(node, prefix)
        return res
    