from collections import defaultdict as dd


'''

Alien dictionary

You are given an array of words where each word consists of lowercase English letters.
All words are initially, wehn giving to you, sorted lexicographically by some unknown rule, according to some alien language.
You are also given k, the number of words in the dictionary.

Your task is to return a string representing the order of letters in the alien language. If it is impossible to determine the order, return an empty string.

'''

def toposort(graph, n):
    # graph : adjacency list representation
    indegree = [0] * n
    for i in range(n):
        for j in graph[i]:
            indegree[j] += 1
    q = [i for i in range(n) if indegree[i] == 0]
    topo = []
    while q:
        node = q.pop(0)
        topo.append(node)
        for v in graph[node]:
            indegree[v] -= 1
            if indegree[v] == 0:
                q.append(v)
    return topo


def alienOrder(words, k):
    g = dd(list)
    for i in range(len(words)-1):
        for j in range(min(len(words[i]), len(words[i+1]))):
            if words[i][j] != words[i+1][j]:
                g[ord(words[i][j])-ord('a')].append(ord(words[i+1][j])-ord('a'))
                break
    topo = toposort(g, k)
    return ''.join(map(lambda x: chr(ord('a') + x), topo))


def test():
    words = [
        'baa', 'abcd', 'abca', 'cab', 'cad'
    ]
    k = 4
    print(alienOrder(words, k))
    
def test2():
    
    # print 'a' to 'z'
    for i in range(26):
        print(chr(ord('a') + i), end=' ')
            
test2()