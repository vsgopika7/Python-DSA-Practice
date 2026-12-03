class StackImplementation:
    stack=[]
    def push(self,ele):
        self.stack.append(ele)
        print(self.stack)

    def pop(self):
        if(len(self.stack)==0):
           print("stack is empty")
        else:
             print(self.stack.pop())
    def peek(self):
        if(len(self.stack))==0:
           print("stack is empty")
        else:
            print(self.stack[-1])
    def display(self):
        if(len(self.stack))==0:
           print("stack is empty")
        else:
            print("the elements in stack")
            for i in self.stack:
                print(i)
obj=StackImplementation()
obj.push(10)

obj.push(20)
obj.peek()
obj.display()
