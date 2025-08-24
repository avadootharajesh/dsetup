def morrisinorder(root):
    inorder = []
    while root:
        if not root.left:
            inorder.append(root.data)
            root = root.right
        else:
            prev = root.left
            while prev.right and prev.right != root: prev = prev.right
            if not prev.right:
                prev.right = root
                root = root.left
            else:
                prev.right = None
                inorder.append(root.data)
                root = root.right
    return inorder


def morrispreorder(root):
    preorder = []
    while root:
        if not root.left:
            preorder.append(root.data)
            root = root.right
        else:
            prev = root.left
            while prev.right and prev.right != root: prev = prev.right
            if not prev.right:
                prev.right = root
                preorder.append(root.data)
                root = root.left
            else:
                prev.right = None
                root = root.right
    return preorder


# may be correct / not sure
def morrispostorder(root):
    postorder = []
    while root:
        if not root.left:
            postorder.append(root.data)
            root = root.right
        else:
            prev = root.left
            while prev.right and prev.right != root: prev = prev.right
            if not prev.right:
                prev.right = root
                root = root.left
            else:
                prev.right = None
                curr = root.right
                while curr and curr.left != root: curr = curr.left
                root = curr
        if not root: return postorder
    return postorder