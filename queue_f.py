class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class queue:
    def __init__(self):
        self.front = None
        self.rear=None
    def enqueue(self,new_node):
        if self.rear:
            self.rear.next=new_node
            self.rear=new_node
        else:
            self.rear=self.front=new_node
    def dequeue(self):
        if self.front:
            self.front=self.front.next
            if self.front is None:
                self.rear = None
            temp=None
            
    def print(self):
        temp=self.front
        print("elements",end =" ")
        while temp:
            print(temp.data)
            temp=temp.next
q=queue()
q.enqueue(Node(40)) 
q.enqueue(Node(23))  
q.enqueue(Node(90))  
q.enqueue(Node(49))  
q.enqueue(Node(30))  
q.print()
q.dequeue()
q.print()