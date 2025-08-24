class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.parent = None

class SplayTree:
    def __init__(self):
        self.root = None

    def right_rotate(self, x):
        y = x.left
        x.left = y.right
        if y.right:
            y.right.parent = x
        y.parent = x.parent
        if not x.parent:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y
        y.right = x
        x.parent = y

    def left_rotate(self, x):
        y = x.right
        x.right = y.left
        if y.left:
            y.left.parent = x
        y.parent = x.parent
        if not x.parent:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y

    def splay(self, node):
        while node.parent:
            if not node.parent.parent:
                if node == node.parent.left:
                    self.right_rotate(node.parent)
                else:
                    self.left_rotate(node.parent)
            elif node == node.parent.left and node.parent == node.parent.parent.left:
                self.right_rotate(node.parent.parent)
                self.right_rotate(node.parent)
            elif node == node.parent.right and node.parent == node.parent.parent.right:
                self.left_rotate(node.parent.parent)
                self.left_rotate(node.parent)
            elif node == node.parent.right and node.parent == node.parent.parent.left:
                self.left_rotate(node.parent)
                self.right_rotate(node.parent)
            else:
                self.right_rotate(node.parent)
                self.left_rotate(node.parent)

    def insert(self, key):
        new_node = Node(key)
        y = None
        x = self.root
        while x:
            y = x
            if new_node.key < x.key:
                x = x.left
            else:
                x = x.right
        new_node.parent = y
        if not y:
            self.root = new_node
        elif new_node.key < y.key:
            y.left = new_node
        else:
            y.right = new_node
        self.splay(new_node)

    def search(self, key):
        node = self.root
        while node:
            if key < node.key:
                node = node.left
            elif key > node.key:
                node = node.right
            else:
                self.splay(node)
                return node
        return None

    def inorder_traversal(self, node):
        if node:
            self.inorder_traversal(node.left)
            print(node.key, end=" ")
            self.inorder_traversal(node.right)

    def print_tree(self):
        self.inorder_traversal(self.root)
        print()
