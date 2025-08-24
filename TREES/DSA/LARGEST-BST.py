class SNode:
    def __init__(self, size, Max, Min):
        self.size = size
        self.Max = Max
        self.Min = Min

def largestBSTSubtree(root):
    if not root: return SNode(0, float('-inf'), float('inf'))
    left = largestBSTSubtree(root.left)
    right = largestBSTSubtree(root.right)
    size = left.size + right.size + 1
    if left.Max < root.data < right.Min: return SNode(size, max(root.data, right.Max), min(root.data, left.Min))
    return SNode(max(left.size, right.size), float('inf'), float('-inf'))