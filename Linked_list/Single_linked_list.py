class LinkedList:
    def __init__(self,data):
        self.data=data
        self.next=None


class SingleLinkedList:
    def __init__(self):
        self.head=None
    #add one node at begining --->
    #change present headnode to point the newnode.next
    
    def insert_start(self,data):
        new_node=LinkedList(data)
        new_node.next=self.head
        self.head=new_node
        print('one node added at first')
        
    '''add one node at last'''
    def insert_end(self,data):
        new_node=LinkedList(data)
        #if list is empty
        if self.head==None:
            new_node.next=self.head
            self.head=new_node
            print('one node added at end')
        else:
            #initialize head to current variable and check current
            current=self.head
            while current.next:
                current=current.next
            current.next=new_node
            print('one node added at end')
            
    '''display the nodes'''
    def display_list(self):
        if self.head==None:
            print('list is empty')
        else:
            current=self.head
            while current: 
                print(current.data)
                current=current.next
                
    ''''insertion at particular position'''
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
    def insert_between(self,data,index):
        if 0<=index<=len(self):
            if index==0:
                return self.insert_start()
            elif index==len(self):
                return self.insert_end()
            else:
                newnode=LinkedList(data)
                prevnode=self[index-1]
                nextnode=self[index]
                prevnode.next=newnode
                newnode.next=nextnode
            print('inserted node at between')
            
    '''-----------------deletion------------------
    ----#deletion at start----------'''

    def delete_start(self):
        if self.head==None:
            print("list is empty")
        else:
            self.head=self.head.next
            print("Node is deleted at start")
    #delete at the end
    def delete_end(self):
        if self.head is None:
            print("list is empty")
        elif self.head.next==None:
            self.head=None
            print("Last node deleted")
        else:
            current=self.head
            while current.next.next:
                current= current.next
            current.next=None
            print("Last node deleted")
    #delete at the index position       
    def delete_between(self,index):
        if 0<index<len(self):
            if index==len(self):
                self.delete_end()
            elif index == 0:
                self.delete_start()
            else:
                prevnode = self[index - 1]
                prevnode.next = prevnode.next.next
                print("Node deleted at position", index)
obj=SingleLinkedList()
obj.insert_start(10)
obj.insert_end(20)
obj.insert_end(30)
obj.insert_start(40)
obj.display_list()
obj.insert_between(88,2)
obj.display_list()
