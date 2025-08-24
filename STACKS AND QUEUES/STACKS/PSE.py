'''

Previous Smaller Element

'''

def pse(arr):
    stack = []
    result = [-1]*len(arr)
    for i in range(len(arr)):
        while stack and arr[stack[-1]] >= arr[i]:
            stack.pop()
        if stack: result[i] = arr[stack[-1]]
        stack.append(i)
    return result


print(*pse([1, 0, 2, 1, 3, 5, 4, 3]))