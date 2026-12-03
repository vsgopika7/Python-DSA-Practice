from collections import deque
class Deque_Implementation:
    dq=deque()
    def pushLeft(self,ele):
        self.dq.appendleft(ele)
        return self.dq
        
    def pushRight(self,ele):
        self.dq.append(ele)
    def popLeft():
        self.dq.popleft()
    def popRight():
        self.dq.pop()
    def display(self):
        return self.dq
    
obj=Deque_Implementation()
print(obj.pushLeft(10))
obj.pushRight(20)
obj.pushLeft(30)
print(obj.display())
