'''

Stock Span

Problem :
 => Given : array of prices
 => Find the span of stock for each day

Example :
    Input : [100, 80, 60, 70, 60, 75, 85]
    Output : [1, 1, 1, 2, 1, 4, 6]

Explanation :
    Maximum number of consecutive days at which the prices of stocks are less than the current day

'''

def stockspan(arr, n):
    res = []
    i = -1
    stack = []
    
    while i < n:
    
        if stack and stack[-1]>arr[i]: res.append(1)
        else:
            while stack and stack[-1]<=arr[i]: stack.pop()
            res.append(i-stack[-1] if stack else i+1)
        stack.append(arr[i])
        
        i+=1