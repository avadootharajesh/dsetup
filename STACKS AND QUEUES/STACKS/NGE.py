'''

Given an array arr[] of size N having distinct elements, the task is to find the next greater element for each element of the array in order of their appearance in the array.

'''


def nge(arr):
    n = len(arr)
    st = []
    res = [-1] * n
    for i in range(n-1, -1, -1):
        while st and arr[st[-1]] <= arr[i]: st.pop()
        if st: res[i] = arr[st[-1]]
        st.append(i)
    return res


# From front

def ngeF(arr):
    n = len(arr)
    st = []
    res = [-1] * n
    for i in range(n):
        while st and arr[st[-1]] < arr[i]: res[st.pop()] = arr[i]
        st.append(i)
    return res



