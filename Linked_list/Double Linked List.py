class node:
    def __init__(self,data):
        self.data=data
        self.prev=None
        self.next=None
'''
n1=node(10)
n2=node(20)
n3=node(30)

n1.next=n2
n2.next=n3
n3.prev=n2
n2.prev=n1

ptr=n1
while ptr:
    print(ptr.data,end='->')
    ptr=ptr.next'''
    
class Double:
    def __init__(self):
        self.head=None
        self.tail=None
    def insert_start(self,data):
        if self.head==None:
            new_node=node(data)
            new_node.next=self.head
            self.head=new_node
            self.tail=new_node
        else:
            new_node=node(data)
            new_node.next=self.head
            self.head.prev=new_node
            self.head=new_node
    def insert_end(self,data):
        if self.head==None:
            new_node=node(data)
            new_node.next=self.head
            self.head=new_node
            self.tail=new_node
        else:
            new_node=node(data)
            self.tail.next=new_node
            new_node.prev=self.tail
            self.tail=new_node
    def display(self):
        if self.head==None:
            print("list is empty")
        else:
            current=self.head
            while current:
                print(current.data)
                current=current.next
    
    def __getitem__(self,index): #used to do indexing in the linked list
        count=0
        current=self.head
        while count<index:
            current=current.next
            count+=1
        return current
    
    def __len__(self):# to know the length or no. of elements
        count=0
        current=self.head
        while current:
            count+=1
            current=current.next
        return count
    def insert_between(self,index,data):
        if 0<=index<=len(self):
            if index==0:
                return self.insert_start()
            elif index==len(self):
                return self.insert_end()
            else:
                new_node=node(data)
                prev_node=self[index-1]
                next_node=self[index]
                prev_node.next=new_node
                new_node.prev=prev_node
                new_node.next=next_node
                next_node.prev=new_node
        else:
            print('invalid index')
    # deletion

    def delete_start(self):
        if self.head==None:
            print("list is empty")
        elif self.head==self.tail:
            self.head=None
            self.tail=None
            print('deleted the first node')
        else:
            tempnode=self.head
            self.head=self.head.next
            self.head.prev=None
            tempnode.next=None
            print("deleted:",tempnode.data)
    def delete_end(self):
        if self.head==None:
            print("list is empty")
        elif self.head==self.tail:
            self.head=None
            self.tail=None
            print('deleted the last node')
        else:
            tempnode=self.tail
            self.tail=self.tail.prev
            self.tail.next=None
            tempnode.prev=None
            print("deleted:",tempnode.data)
    def delete_between(self, index):
        if 0 < index < len(self) - 1:
            
            tempnode = self[index]

            prev_node = tempnode.prev
            next_node = tempnode.next

            prev_node.next = next_node
            next_node.prev = prev_node

            tempnode.prev = None
            tempnode.next = None

            print("deleted:", tempnode.data)

        else:
            print("invalid index")
            
obj=Double()
obj.insert_start(10)
obj.insert_end(20)
obj.insert_end(30)
obj.insert_end(40)
obj.insert_between(1,88)
obj.display()
#obj.delete_start()
#obj.delete_end()
obj.delete_between(2)

