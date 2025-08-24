# Children sum problem
# value of a node = sum of all the values of its children
# if leafnode : do nothing
# you can only increase the value of a node by +1

class Node:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

isleaf = lambda node: node.left is None and node.right is None

def childrenSum(root):
    if not root: return
    childrenvals = 0
    if root.left: childrenvals += root.left.val
    if root.right: childrenvals += root.right.val
    
    if childrenvals >= root.val: root.val = childrenvals
    else:
        if root.left: root.val = root.left.val
        elif root.right: root.val = root.right.val
    
    childrenSum(root.left)
    childrenSum(root.right)
    
    tot = 0
    if root.left: tot += root.left.val
    if root.right: tot += root.right.val
    if root.left or root.right: root.val = tot
    