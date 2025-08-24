def maxdepth(root):
    if not root: return 0
    return 1 + max(maxdepth(root.left), maxdepth(root.right))