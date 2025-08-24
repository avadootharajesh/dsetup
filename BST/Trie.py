# Trie Implementation

class Node:
    def __init__(self):
        self.children = {}
        self.isend = False

class Trie:
    def __init__(self):
        self.root = Node(None)

    def insert(self, word):
        curr = self.root
        for i in word:
            if i not in curr.children:
                curr.children[i] = Node()
            curr = curr.children[i]
        curr.isend = True

    def search(self, word):
        curr = self.root
        for i in word:
            if i not in curr.children:
                return False
            curr = curr.children[i]
        return curr.isend
    
    def startsWith(self, word):
        curr = self.root
        for i in word:
            if i not in curr.children:
                return False
            curr = curr.children[i]
        return True
    
    def deleteword(self, word):
        def deletehelper(node, word, index):
            if index == len(word):
                if node.isend:
                    node.isend = False
                    return len(node.children) == 0
                return False
            ch = word[index]
            if ch not in node.children: return False
            shoulddelete = deletehelper(node.children[ch], word, index+1)
            if shoulddelete:
                del node.children[ch]
                return len(node.children) == 0
            return False
        deletehelper(self.root, word, 0)
        
    def countwords(self):
        def counthelper(node):
            count = 1 if node.isend else 0
            for i in node.children: count += counthelper(node.children[i])
            return count
        return counthelper(self.root)
    
    def autocompletesuggestions(self, word):
        curr = self.root
        def findwords(node, word):
            results = []
            if node.isend: results.append(word)
            for char, childnode in node.children.items(): results.extend(findwords(childnode, word+char))
            return results
        for i in word:
            if i not in curr.children: return []
            curr = curr.children[i]
        return findwords(curr, word)
    
    def isexists(self, word):
        return self.search(word)
    
    def getallwords(self):
        return self.autocompletesuggestions("")
    
    def getallwords2(self):
        def collect(node, word):
            results = []
            if node.isend: results.append(word)
            for char, childnode in node.children.items(): results.extend(collect(childnode, word+char))
            return results
        return collect(self.root, "")
    
    def numberofwordswithprefix(self, prefix):
        return len(self.autocompletesuggestions(prefix))
    
    def longestcommonprefix(self, word):
        curr = self.root
        prefix = ''
        while len(curr.children) == 1 and not curr.isend:
            char, curr = next(iter(curr.children.items()))
            prefix += char
        return prefix
    
    def visualize(self):
        def visualizehelper(node, word):
            if node.isend: print(word)
            for char, childnode in node.children.items(): visualizehelper(childnode, word+char)
        visualizehelper(self.root, '')
    
    
    