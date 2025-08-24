# Check if given string of paranthesis is valid or not

def isvalid(s):
    stack = []
    for i in s:
        if i=='(': stack.append(')')
        elif i=='[': stack.append(']')
        elif i=='{': stack.append('}')
        elif not stack or i!=stack.pop(): return False
    return not stack


# Generate Parenthesis of given length of open paranthesis

def generateParenthesis(n):
    paranthesislist = []
    def helper(opening, closing, paranthesis):
        if len(paranthesis) == 2*n:
            paranthesislist.append(paranthesis)
            return
        if opening < n: helper(opening+1, closing, paranthesis+'(')
        if closing < opening: helper(opening, closing+1, paranthesis+')')
    helper(0, 0, '')
    return paranthesislist


# Remove outermosting paranthesis from given string

def removeOuterParentheses(s):
    stack = []
    open = 0
    for i in s:
        if i == '(':
            open += 1
            if open > 1: stack.append(i)
        elif i == ')':
            open -= 1
            if open > 0: stack.append(i)
    return ''.join(stack)