class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class stack:
    def __init__(self):
        self.top=None
    def isempty(self):
        return self.top is None
    def maxvalue(self,max):
        count=0
        temp=self.top
        while temp:
            count=count+1
            temp=temp.next
        return count<max
    def push(self,new_node):
        if  self.maxvalue(4):
            new_node.next=self.top
            self.top=new_node
        else:
            print("overloaded")
    def pop(self):
        if self.isempty():
            print("empty")
        else:
            temp=self.top
            print("poped",temp.data)
            self.top=temp.next
            temp=None
        
    def print(self):
        temp=self.top
        print("element")
        while temp:
            print(temp.data)
            temp=temp.next
        
s=stack()
s.push(Node(67))
s.push(Node(60))
s.push(Node(34))
s.push(Node(56))
s.push(Node(45))
s.push(Node(64))
s.print()
s.pop()
s.print()
