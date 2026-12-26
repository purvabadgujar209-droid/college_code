class Node:
    def __init__(self,data):
        self.prev=None
        self.data=data
        self.next=None
class SLL:
    def __init__(self):
        self.head=None
    def append(self,new_node):
        if self.head is None:
            self.head = new_node
        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=new_node
            new_node.prev=temp
    def insert(self,new_node,pos):
        if pos==1:
            new_node.next=self.head
            self.head.prev=new_node
            self.head=new_node
        else:
            p=1
            temp=self.head
            while(p!=pos-1 and temp.next):
                temp=temp.next
                p=p+1
            new_node.next=temp.next
            temp.next=new_node
    def delete(self,value):
        prev=None
        temp=self.head
        if temp.data==value:
            self.head=self.head.next
        else:
            while(temp and temp.data!=value):
                prev=temp
                temp=temp.next
                if temp==None:
                    print("enmpty")
                    return
            prev.next=temp.next
    def print(self):
        temp=self.head
        print("element")
        while temp:
            print(temp.data)
            temp=temp.next
s=SLL()
s.append(Node(34))
s.append(Node(90))
s.append(Node(54))
s.append(Node(88))
s.append(Node(12))
s.print()
s.insert(Node(22),2)
s.print()
s.delete(88)
s.print()