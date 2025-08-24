from collections import deque as dq

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        
def serialize(root):
    if not root: return ''
    s = ''
    q = dq([root])
    while q:
        node = q.popleft()
        if not node: s += '#'
        else:
            s += str(node.data)
            q.append(node.left)
            q.append(node.right)
    return s

def deserialize(data):
    if not data: return None
    nodes = list(data)
    root = Node(int(nodes[0]))
    q = dq([root])
    i = 1
    while q:
        node = q.popleft()
        if nodes[i] != '#':
            node.left = Node(int(nodes[i]))
            q.append(node.left)
        i += 1
        if nodes[i] != '#':
            node.right = Node(int(nodes[i]))
            q.append(node.right)
        i += 1
    return root