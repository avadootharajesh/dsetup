from collections import defaultdict as dd
from collections import deque as dq


'''

Word Ladder - I

Given two words (beginWord and endWord), and a dictionary's word list, find the length of shortest transformation sequence from beginWord to endWord, such that:

Only one letter can be changed at a time.
Each transformed word must exist in the word list. Note that beginWord is not a transformed word.
Note:

Return 0 if there is no such transformation sequence.
All words have the same length.
All words contain only lowercase alphabetic characters.
You may assume no duplicates in the word list.
You may assume beginWord and endWord are non-empty and are not the same.

Example 1:

Input:
beginWord = "hit",
endWord = "cog",
wordList = ["hot","dot","dog","lot","log","cog"]

Output: 5

Explanation: As one shortest transformation is "hit" -> "hot" -> "dot" -> "dog" -> "cog",
return its length 5.

'''

def ladderLength(beginWord, endWord, wordList):
    n = len(beginWord)
    wordset = set(wordList)
    if endWord not in wordset: return 0
    queue = [(beginWord, 1)]
    while queue:
        word, level = queue.pop(0)
        if word == endWord: return level
        for i in range(n):
            for c in 'abcdefghijklmnopqrstuvwxyz':
                new_word = word[:i] + c + word[i+1:]
                if new_word in wordset:
                    wordset.remove(new_word)
                    queue.append((new_word, level+1))
    return 0


'''

If you are asked to return the all paths, you can use the below code

'''

def ladderLength(beginWord, endWord, wordList):
    n = len(beginWord)
    wordset = set(wordList)
    if endWord not in wordset: return 0
    
    # Here, the q stores the sequence of transformations
    q = dq([[beginWord]])
    ans = [] # Stores all the paths
    # Delete the word from wordset only after all paths of a transformation are collected
    used = []
    
    currlevel = 0
    
    while q:
        words = q.popleft()
        
        if len(words) > currlevel:
            currlevel += 1
            for i in used: wordset.remove(i)
            used = []
        
        currword = words[-1]
        
        if currword == endWord: ans.append(words)
            
        
        for i in range(len(currword)):
            orginalchar = currword[i]
            for c in 'abcdefghijklmnopqrstuvwxyz':
                currword = currword[:i] + c + currword[i+1:]
                if currword in wordset:
                    words.append(currword)
                    q.append(words)
                    words.pop()
                    used.append(currword)
            currword = currword[:i] + orginalchar + currword[i+1:]
        
    return ans




'''

TLE ?
Use this hack.

'''

def ladderLength(beginWord, endWord, wordList):
    
    wordset = set(wordList)
    wordset.remove(beginWord)
    
    sz = len(beginWord)
    
    q = dq([beginWord])
    m = {
        beginWord: 1
    }
    
    while q:
        word = q.popleft()
        if word == endWord: 
            break
        
        for i in range(sz):
            orig = word[i]
            for c in 'abcdefghijklmnopqrstuvwxyz':
                new_word = word[:i] + c + word[i+1:]
                if new_word in wordset:
                    wordset.remove(new_word)
                    if new_word not in m:
                        m[new_word] = m[word] + 1
                        q.append(new_word)
            word = word[:i] + orig + word[i+1:]
            
            
    ans = []
    
    def dfs(word, seq):
        if word == beginWord:
            ans.append(seq[::-1])
            return
        
        for i in range(sz):
            orig = word[i]
            for c in 'abcdefghijklmnopqrstuvwxyz':
                word = word[:i] + c + word[i+1:]
                if word in m and m[word] == m[word] - 1:
                    seq.append(word)
                    dfs(word, seq)
                    seq.pop()
            word = word[:i] + orig + word[i+1:]
            
    if endWord in m: dfs(endWord, [endWord])
        
    return ans