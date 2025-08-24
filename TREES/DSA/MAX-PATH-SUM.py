# Max path sum in binary tree

def maxPathSum(root):
    maxSum = float('-inf')
    def dfs(node):
        nonlocal maxSum
        if not node: return 0
        left = max(0, dfs(node.left))
        right = max(0, dfs(node.right))
        maxSum = max(maxSum, node.val + left + right)
        return node.val + max(left, right)
    dfs(root)
    return maxSum


# Description of the following in Python

# 1. nonlocal : A nonlocal variable is a variable that is not local to a function, but is local to the module, class or function that contains the definition of the variable.
# => Used to modify a global variable from inside a function

# 2. global : The global keyword is used to modify a global variable from inside a function
# => Used to modify a global variable from inside a function
# Example :

# def func():
#     global x
#     x = 10

# x = 0
# func()
# print(x)


# 3. local : The local keyword is used to modify a local variable from inside a function
# => Used to modify a local variable from inside a function

# def func():
#     x = 10
#     return x

# x = 0
# func()
# print(x)


# 4. static : The static keyword is used to modify a static variable from inside a function
# => Used to modify a static variable from inside a function

# def func():
#     static x = 10
#     return x

# x = 0
# func()
# print(x)


# 5. lru_cache : The lru_cache decorator is used to cache the result of a function call
# => Used to cache the result of a function call

# @lru_cache(maxsize=None)
# def fib(n):
#     if n == 0:
#         return 0
#     if n == 1:
#         return 1
#     return fib(n-1) + fib(n-2)

# print(fib(10))

# 6. classmethod : The classmethod decorator is used to create a class method
# => Used to create a class method

# class MyClass:
#     @classmethod
#     def my_method(cls):
#         pass

# 7. staticmethod : The staticmethod decorator is used to create a static method
# => Used to create a static method

# class MyClass:
#     @staticmethod
#     def my_method():
#         pass

# 8. property : The property decorator is used to create a property
# => Used to create a property

# class MyClass:
#     @property
#     def my_property(self):
#         pass