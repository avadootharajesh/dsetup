'''

Given a string s containing only three types of characters: '(', ')' and '*', give various outputs based on functions.

'''

priority = lambda x : 2 if x == '^' else 1 if x in '*/' else 0


def infixToPostfix(s):
    st = []
    ans = ''
    for i in s:
        if i.isalnum(): ans += i
        elif i == '(': st.append(i)
        elif i == ')':
            while st and st[-1] != '(': ans += st.pop()
            st.pop()
        else:
            while st and st[-1] != '(' and priority(i) <= priority(st[-1]): ans += st.pop()
            st.append(i)
    
    while st: ans += st.pop()
    return ans


def infixToPrefix(s):
    s = list(s[::-1])
    for i in range(len(s)):
        if s[i] == ')': s[i] = '('
        elif s[i] == '(': s[i] = ')'
    
    def thisInfixToPostfix(s):
        s = ['('] + s + [')']
        st = []
        ans = ''
        for i in s:
            if i.isalnum(): ans += i
            elif i == '(': st.append(i)
            elif i == ')':
                while st and st[-1] != '(': ans += st.pop()
                st.pop()
            else:
                if i == '^':
                    while st and priority(i) <= priority(st[-1]): ans += st.pop()
                else:
                    while st and priority(i) < priority(st[-1]): ans += st.pop()
                st.append(i)
        
        while st: ans += st.pop()
        return ans

    s = list(thisInfixToPostfix(s)[1:-1])
    for i in range(len(s)):
        if s[i] == ')': s[i] = '('
        elif s[i] == '(': s[i] = ')'
    return s


def postfixToInfix(s):
    st = []
    for i in s:
        if i.isalnum(): st.append(i)
        elif i == '(': st.append(i)
        elif i == ')':
            while st and st[-1] != '(': st.append(')')
            st.pop()
        else:
            y = st.pop()
            x = st.pop()
            st.append('(' + x + i + y + ')')
    return st.pop()

def prefixToInfix(s):
    s = list(s[::-1])
    for i in range(len(s)):
        if s[i] == ')': s[i] = '('
        elif s[i] == '(': s[i] = ')'
    
    def thisPrefixToPostfix(s):
        s = ['('] + s + [')']
        st = []
        ans = ''
        for i in s:
            if i.isalnum(): ans += i
            elif i == '(': st.append(i)
            elif i == ')':
                while st and st[-1] != '(': ans += st.pop()
                st.pop()
            else:
                x = st.pop()
                y = st.pop()
                st.append('(' + x + i + y + ')')
        
        while st: ans += st.pop()
        return ans
    
    s = list(thisPrefixToPostfix(s)[1:-1])
    for i in range(len(s)):
        if s[i] == ')': s[i] = '('
        elif s[i] == '(': s[i] = ')'
    
    return postfixToInfix(s)

def postfixToPrefix(s):
    st = []
    for i in s:
        if i.isalnum(): st.append(i)
        elif i == '(': st.append(i)
        elif i == ')':
            while st and st[-1] != '(':
                x = st.pop()
                y = st.pop()
                st.append(i + x + y)
            st.pop()
        else:
            x = st.pop()
            y = st.pop()
            st.append(i + x + y)
    return st.pop()

def prefixToPostfix(s):
    s = list(s[::-1])
    for i in range(len(s)):
        if s[i] == ')': s[i] = '('
        elif s[i] == '(': s[i] = ')'
    
    def thisPrefixToPostfix(s):
        s = ['('] + s + [')']
        st = []
        ans = ''
        for i in s:
            if i.isalnum(): st.append(i)
            elif i == '(': st.append(i)
            elif i == ')':
                while st and st[-1] != '(':
                    x = st.pop()
                    y = st.pop()
                    st.append(x + y + i)
                st.pop()
            else:
                x = st.pop()
                y = st.pop()
                st.append(x + y + i)
        
        while st: ans += st.pop()
        return ans
    
    s = list(thisPrefixToPostfix(s)[1:-1])
    for i in range(len(s)):
        if s[i] == ')': s[i] = '('
        elif s[i] == '(': s[i] = ')'
    return s



    

print(infixToPrefix("A*B+C/D"))

