'''

Next Smaller Element

'''


def nse(arr):
    stack = []
    res = []
    for i in range(len(arr)-1, -1, -1):
        while stack and stack[-1] >= arr[i]: stack.pop()
        res.append(stack[-1] if stack else -1)
        stack.append(arr[i])
    return res


# From front

def nseF(arr):
    stack = []
    res = [-1] * len(arr)
    for i in range(len(arr)):
        while stack and arr[stack[-1]] > arr[i]: res[stack.pop()] = arr[i]
        stack.append(i)
    return res

print(*nseF([1, 0, 2, 1, 3, 5, 4, 3]))

