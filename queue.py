class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Queue:
    def __init__(self):
        self.rear = None
        self.front =None
    def enqueue(self,new_node):
        if self.rear:
            
            self.rear.next=new_node
            self.rear=new_node
        else:
            self.front=self.rear=new_node
    def dequeue(self):
        if self.front:
            temp=self.front
            self.front=self.front.next
            if self.front is None:
                self.rear =None
            temp=None
        else:
            
            
            
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
    def print(self):
        temp=self.front
        while temp:
            print(temp.data)
            temp=temp.next
q=Queue()
q.enqueue(Node(10))
q.enqueue(Node(20))
q.enqueue(Node(30))
q.enqueue(Node(40))
q.enqueue(Node(50))
q.print()
q.dequeue()
print()


