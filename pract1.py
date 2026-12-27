class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class sll:
    def __init__(self):
        self.head=None
    def append(self,new_node):
        if self.head is None:
            self.head=new_node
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
                
                temp=temp.next
                p=p+1
            new_node.next=temp.next
            temp.next=new_node
    def delete(self,val):
        prev=None
        temp=self.head
        if temp.data==val:
            return True
        else:
            while(temp and temp.data!=val):
                prev=temp
                temp=temp.next
                if temp==None:
                    print("found")
            prev.next=temp.next
    def print(self):
        temp=self.head
        while temp:
            print(temp.data)
            temp=temp.next
c=sll()
c.append(Node(55))
c.append(Node(59))
c.append(Node(23))
c.append(Node(47))
c.append(Node(34))
c.print()
print("del")
c.delete(23)
c.print()
print("insert")
c.insert(Node(77),2)
c.print()
                
                
                
    
        