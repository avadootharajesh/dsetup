
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def constructTree(preorder, inorder):
    inmap = {v: i for i, v in enumerate(inorder)}
    return helper(preorder, 0, len(preorder) - 1, inorder,  0, len(inorder) - 1, inmap)

def helper(preorder, ps, pe, inorder, is_, ie, inmap):
    if ps > pe or is_ > ie: return None
    
    root = TreeNode(preorder[ps])
    idx = inmap[preorder[ps]]
    leftnums = idx - is_
    
    root.left = helper(preorder, ps + 1, ps + leftnums, inorder, is_, idx - 1, inmap)
    root.right = helper(preorder, ps + leftnums + 1, pe, inorder, idx + 1, ie, inmap)
    return root


# ----------------------------------------------------------------------------------------------- #


def constructTree(postorder, inorder):
    inmap = {v: i for i, v in enumerate(inorder)}
    index = len(postorder) - 1
    
    def helper(ins, ine):
        if ins > ine: return None
        
        root = TreeNode(postorder[index])
        index -= 1
        idx = inmap[root.val]
        
        if ins == ine: return root
        
        root.right = helper(idx + 1, ine)
        root.left = helper(ins, idx - 1)
        return root
        
    
    return helper(0, len(postorder) - 1)


# Construct bst from preorder

def constructTree(preorder):
    n = len(preorder)
    index = 0
    
    def helper(preorder, index, n, minval, maxval):
        if index == n: return None
        if not minval < preorder[index] < maxval: return None
        root = TreeNode(preorder[index])
        index += 1
        if index < n: root.left = helper(preorder, index, n, minval, root.val)
        if index < n: root.right = helper(preorder, index, n, root.val, maxval)
        return root
    
    return helper(preorder, index, n, float('-inf'), float('inf'))