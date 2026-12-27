class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class stack:
    def __init__(self):
        self.top =None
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
        if self.maxvalue(6):
            new_node.next=self.top
            self.top=new_node
        else:
            print("Overloaded")
    def pop(self):
        temp=self.top
        print("poped",temp.data)
        self.top=temp.next
        temp=None
    def reverse(self):
        temp=self.top
        print("reversed")
        while temp:
            st.push(Node(temp.data))
            temp=temp.next
    def print(self):
        temp=self.top
        print("Elements")
        while temp:
            print(temp.data)
            temp=temp.next
s=stack()
st=stack()
s.push(Node(45))
s.push(Node(95))
s.push(Node(75))
s.push(Node(55))
s.push(Node(25))
s.print()
s.pop()
s.print()
s.reverse()
st.print()

        
        
            