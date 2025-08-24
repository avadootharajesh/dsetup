'''

Given a set of instructions
Implement a min stack

'''

def minstack(instructions, values, n):
    stack = []
    minelement = float('inf')
    # first statement is initiialization
    # so, we can start from 1
    for i in range(1, n):
        if instructions[i] == 'push':
            if not stack:
                stack.append(values[i])
                minelement = values[i]
            else:
                if values[i] < minelement:
                    minelement = values[i]
                    stack.append(2 * values[i] - minelement)
                else:
                    stack.append(values[i])
        elif instructions[i] == 'pop':
            if not stack: continue
            val = stack.pop()
            if val < minelement:
                minelement = 2 * minelement - val
            elif val == minelement:
                if stack: minelement = stack[-1]
                else: minelement = float('inf')
        elif instructions[i] == 'min':
            if minelement == float('inf'): print(-1)
            else: print(minelement)
        
        elif instructions[i] == 'top':
            if not stack: print(-1)
            else:
                val = stack[-1]
                if val < minelement: print(2 * minelement - val)
                else: print(val)
