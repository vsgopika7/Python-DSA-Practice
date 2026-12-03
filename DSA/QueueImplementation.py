class QueueImplementation:
    queue=[]
    def enqueue(self,ele):
        self.queue.append(ele)
        print("Queue:",self.queue)

    def dequeue(self):
        if(len(self.queue)==0):
           print("queue is empty")
        else:
             print("Dequeued ele:",self.queue.pop(0))
    def peek(self):
        if(len(self.queue))==0:
           print("queue is empty")
        else:
            print("peek:",self.queue[-1])
    def display(self):
        if(len(self.queue))==0:
           print("queue is empty")
        else:
            print("the elements in queue")
            for i in self.queue:
                print(i)
obj=QueueImplementation()
obj.enqueue(10)
obj.enqueue(20)
obj.enqueue(30)
obj.dequeue()
obj.peek()
obj.display()
