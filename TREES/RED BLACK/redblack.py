import sys

class Node:
    def __init__(self, data, color="RED"):
        self.data = data
        self.color = color  # RED or BLACK
        self.left = None
        self.right = None
        self.parent = None

class RedBlackTree:
    def __init__(self):
        self.TNULL = Node(0, "BLACK")  # Sentinel node
        self.root = self.TNULL

    def insert(self, key):
        new_node = Node(key)
        new_node.left = self.TNULL
        new_node.right = self.TNULL

        parent = None
        current = self.root

        while current != self.TNULL:
            parent = current
            if new_node.data < current.data: current = current.left
            else: current = current.right

        new_node.parent = parent
        if parent is None: self.root = new_node
        elif new_node.data < parent.data: parent.left = new_node
        else: parent.right = new_node

        new_node.color = "RED"
        self.fix_insert(new_node)

    def fix_insert(self, node):
        while node.parent and node.parent.color == "RED":
            if node.parent == node.parent.parent.left:
                uncle = node.parent.parent.right
                if uncle.color == "RED":
                    node.parent.color = "BLACK"
                    uncle.color = "BLACK"
                    node.parent.parent.color = "RED"
                    node = node.parent.parent
                else:
                    if node == node.parent.right:
                        node = node.parent
                        self.left_rotate(node)
                    node.parent.color = "BLACK"
                    node.parent.parent.color = "RED"
                    self.right_rotate(node.parent.parent)
            else:
                uncle = node.parent.parent.left
                if uncle.color == "RED":
                    node.parent.color = "BLACK"
                    uncle.color = "BLACK"
                    node.parent.parent.color = "RED"
                    node = node.parent.parent
                else:
                    if node == node.parent.left:
                        node = node.parent
                        self.right_rotate(node)
                    node.parent.color = "BLACK"
                    node.parent.parent.color = "RED"
                    self.left_rotate(node.parent.parent)

        self.root.color = "BLACK"

    def left_rotate(self, node):
        y = node.right
        node.right = y.left
        if y.left != self.TNULL: y.left.parent = node
        y.parent = node.parent
        if node.parent is None: self.root = y
        elif node == node.parent.left: node.parent.left = y
        else: node.parent.right = y
        y.left = node
        node.parent = y

    def right_rotate(self, node):
        y = node.left
        node.left = y.right
        if y.right != self.TNULL: y.right.parent = node
        y.parent = node.parent
        if node.parent is None: self.root = y
        elif node == node.parent.right: node.parent.right = y
        else: node.parent.left = y
        y.right = node
        node.parent = y

    def inorder(self, node):
        if node != self.TNULL:
            self.inorder(node.left)
            print(f"{node.data} ({node.color})", end=" ")
            self.inorder(node.right)

    def printTree(self):
        self.inorder(self.root)
        print()
