class Node:
    def __init__(self, key, priority):
        self.key = key
        self.priority = priority
        self.left = None
        self.right = None

class CartesianTree:
    def __init__(self):
        self.root = None

    def merge(self, left, right):
        if not left or not right:
            return left if left else right
        if left.priority > right.priority:
            left.right = self.merge(left.right, right)
            return left
        else:
            right.left = self.merge(left, right.left)
            return right

    def split(self, node, key):
        if not node:
            return None, None
        if key < node.key:
            left, node.left = self.split(node.left, key)
            return left, node
        else:
            node.right, right = self.split(node.right, key)
            return node, right

    def insert(self, key, priority):
        new_node = Node(key, priority)
        if not self.root:
            self.root = new_node
            return
        left, right = self.split(self.root, key)
        self.root = self.merge(self.merge(left, new_node), right)

    def inorder_traversal(self, node):
        if node:
            self.inorder_traversal(node.left)
            print(f"({node.key}, {node.priority})", end=" ")
            self.inorder_traversal(node.right)

    def print_tree(self):
        self.inorder_traversal(self.root)
        print()

# Example usage:
import random
arr = [5, 2, 8, 1, 3]
tree = CartesianTree()
for num in arr:
    tree.insert(num, random.randint(1, 100))
tree.print_tree()