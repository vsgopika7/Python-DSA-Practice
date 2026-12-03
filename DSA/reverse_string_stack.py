def reverse_string(str):
    stack=[]
    result=''
    for ch in str:
        stack.append(ch)
    '''for i in stack:
        print(i)
        result+=stack.pop()
        print(stack)'''
    while stack:
        result+=stack.pop()
    return result

print(reverse_string("python"))
        
