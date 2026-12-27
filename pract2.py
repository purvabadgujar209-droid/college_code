class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class queue:
    def __init__(self):
        self.front=None
        self.rear=None
    def enqueue(self,new_node):
        if self.rear:
            self.rear.next=new_node
            self.rear=new_node
        else:
            self.front=self.rear=new_node
        
    def dequeue(self):
        if self.front:
            self.front=self.front.next
            
            if self.front is None:
                self.rear is None
            temp=None
    def print(self):
        temp=self.front
        while temp:
            print(temp.data)
            temp=temp.next
s=queue()
s.enqueue(Node(9))
s.enqueue(Node(3))
s.enqueue(Node(4))
s.enqueue(Node(5))
s.print()
print("dequeue")
s.dequeue()
s.print()

