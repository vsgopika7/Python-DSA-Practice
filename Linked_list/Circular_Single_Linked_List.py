class CircularLinkedList:
    def __init__(self,data):
        self.data=data
        self.next=None

n1=CircularLinkedList(10)
n2=CircularLinkedList(20)
n3=CircularLinkedList(30)
n1.next=n2
n2.next=n3
n3.next=n1

ptr=n1
while ptr:
    print(ptr.data,end='-')
    ptr=ptr.next
    if ptr==n1:
        break
