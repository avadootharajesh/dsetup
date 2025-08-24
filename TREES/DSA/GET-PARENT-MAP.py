def getparentmap(root):
    parentmap = {}
    def dfs(node, parent):
        if not node: return
        parentmap[node] = parent
        dfs(node.left, node)
        dfs(node.right, node)
    dfs(root, None)
    return parentmap


def getparentmap2(root):
    parentmap = {}
    q = [root]
    while q:
        node = q.pop(0)
        if node.left:
            q.append(node.left)
            parentmap[node.left] = node
        if node.right:
            q.append(node.right)
            parentmap[node.right] = node
    # for nodes that are not there in this : the parent is None
    return parentmap