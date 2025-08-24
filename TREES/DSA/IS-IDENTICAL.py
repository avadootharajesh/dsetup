def isidentical(root1, root2):
    if not root1 and not root2: return True
    if not root1 or not root2: return False
    return root1.data == root2.data and isidentical(root1.left, root2.left) and isidentical(root1.right, root2.right)


def isidentical(root1, root2):
    if not root1 or not root2: return root1 == root2
    # If root1 and root 2 are there : the if condition fails : So, come down : because, when r1 : not r1 = False
    return root1.data == root2.data and isidentical(root1.left, root2.left) and isidentical(root1.right, root2.right)