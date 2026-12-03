def isValidParanthesis(str):
    stack=[]
    for ch in str:
        if ch=='{':
            stack.append('}')
        elif(ch=='['):
            stack.append(']')
        elif(ch=='('):
            stack.append(')')
        else:
            if not stack or stack.pop()!=ch:
                return False
    else:
        return len(stack)==0
print(isValidParanthesis('({[]})'))
