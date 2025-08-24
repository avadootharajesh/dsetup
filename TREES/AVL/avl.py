class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1

class AVLTree:
    
    def __init__(self):
        self.height = lambda x : x.height if x else 0
        self.balance = lambda x : self.height(x.left) - self.height(x.right) if x.left else 0

    def right_rotate(self, y):
        x = y.left
        T2 = x.right
        
        x.right = y
        y.left = T2
        
        y.height = max(self.height(y.left), self.height(y.right)) + 1
        x.height = max(self.height(x.left), self.height(x.right)) + 1
        
        return x
    
    def left_rotate(self, x):
        y = x.right
        T2 = y.left
        
        y.left = x
        x.right = T2
        
        x.height = max(self.height(x.left), self.height(x.right)) + 1
        y.height = max(self.height(y.left), self.height(y.right)) + 1
        
        return y
    
    def insert(self, root, key):
        if not root:
            return Node(key)
        elif key < root.key:
            root.left = self.insert(root.left, key)
        else:
            root.right = self.insert(root.right, key)
        
        root.height = 1 + max(self.height(root.left), self.height(root.right))
        balance = self.balance(root)
        
        if balance > 1 and key < root.left.key: return self.right_rotate(root)
        if balance < -1 and key > root.right.key: return self.left_rotate(root)
        if balance > 1 and key > root.left.key:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)
        if balance < -1 and key < root.right.key:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)
        
        return root
    
    def min_value_node(self, node):
        if node is None or node.left is None: return node
        return self.min_value_node(node.left)
    
    def delete(self, root, key):
        if not root: return root
        elif key < root.key: root.left = self.delete(root.left, key)
        elif key > root.key: root.right = self.delete(root.right, key)
        else:
            if root.left is None: return root.right
            elif root.right is None: return root.left
            temp = self.min_value_node(root.right)
            root.key = temp.key
            root.right = self.delete(root.right, temp.key)
        
        if not root: return root
        
        root.height = 1 + max(self.height(root.left), self.height(root.right))
        balance = self.balance(root)
        
        if balance > 1 and self.balance(root.left) >= 0: return self.right_rotate(root)
        if balance > 1 and self.balance(root.left) < 0:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)
        if balance < -1 and self.balance(root.right) <= 0: return self.left_rotate(root)
        if balance < -1 and self.balance(root.right) > 0:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)
        
        return root
    
    def preorder(self, root):
        if root:
            print(root.key, end=" ")
            self.preorder(root.left)
            self.preorder(root.right)

# Example Usage
tree = AVLTree()
root = None
values = [10, 20, 30, 40, 50, 25]
for v in values:
    root = tree.insert(root, v)

tree.preorder(root)
print("\nDeleting 30")
root = tree.delete(root, 30)
tree.preorder(root)
