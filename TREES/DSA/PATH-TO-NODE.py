def findpath(root, target, path):
    if root is None: return False
    path.append(root.data)
    if root.data == target: return True
    if findpath(root.left, target, path) or findpath(root.right, target, path): return True
    path.pop()
    return False

def pathtonode(root, target):
    if root is None: return None
    if root.data == target: return [root.data]
    path = []
    res = findpath(root, target, path)
    if res: return path
    else: return False