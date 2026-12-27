class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Sll:
    def __init__(self):
        self.head = None
    def append(self,new_node):
        if self.head is None:
            self.head =new_node
        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=new_node
    def insert(self,new_node,pos):
        if pos==1:
            new_node.next=self.head
            self.head=new_node
        else:
            p=1
            temp=self.head
            while(p!=pos-1):
                p+=1
                temp=temp.next
                
            new_node.next=temp.next
            temp.next=new_node
    def delete(self,value):
        prev=None
        temp=self.head
        if temp.data==value:
            self.head=self.head.next
            return
        else:
            while (temp and temp.data!=value):
                prev=temp
                temp=temp.next
            if temp==None:
                print("empty")
            prev.next=temp.next
            
    def print(self):
            temp=self.head
            print("elements",end =" ")
            while temp:
                print(temp.data)
                temp=temp.next
q=Sll()
q.append(Node(40)) 
q.append(Node(23))  
q.append(Node(90))  
q.append(Node(49))  
q.append(Node(30))  
q.print()
q.insert(Node(34),4)
q.print()
q.delete(23)
q.print()                
                
                
            
        
            
            