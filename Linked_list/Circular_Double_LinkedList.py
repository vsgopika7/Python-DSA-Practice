class node:
    def __init__(self,data):
        self.data=data
        self.prev=None
        self.next=None
n1=node(10)
n2=node(20)
n3=node(30)

n1.next=n2
n2.next=n3
n3.next=n1
n3.prev=n2
n2.prev=n1
n1.prev=n3

ptr=n1
while ptr:
    print(ptr.data,end='-')
    ptr=ptr.next
    if ptr==n1:
        break
