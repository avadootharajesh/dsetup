
def diameter(root, ans):
    if not root: return 0
    left = diameter(root.left, ans)
    right = diameter(root.right, ans)
    ans[0] = max(ans[0], left + right + 1)
    return max(left, right) + 1


def treediameter(root):
    if not root: return 0
    ans = [0]
    diameter(root, ans)
    return ans[0]



    