def totalnodes(root):
    if root is None: return 0
    return 1 + totalnodes(root.left) + totalnodes(root.right)

# for complete binary tree : total nodes = 2^h - 1

def totalnodes(root):
    
    if root is None: return 0
    leftheight = height(root.left, 'l')
    rightheight = height(root.right, 'r')
    if leftheight == rightheight: return pow(2, leftheight) - 1
    else: return 1 + totalnodes(root.left) + totalnodes(root.right)

def height(root, direction):
    h = 0
    if direction == 'l':
        while root:
            h += 1
            root = root.left
    else:
        while root:
            h += 1
            root = root.right
    return h