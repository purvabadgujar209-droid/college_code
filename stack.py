class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class stack:
    def __init__(self):
        self.top =None
        
    def isEmpty(self):
        return self.top is None
    def maxcap(self,maxvalue):
        count=0
        temp=self.top
        while temp:
            
            temp=temp.next
            count=count+1
        return count<=maxvalue
    def push(self,new_node):
        if self.maxcap(5):
            new_node.next=self.top
            self.top=new_node
        else:
            print("overloaded")
    def pop(self):
        if self.isEmpty():
            print("stck is empty")
        else:
            temp=self.top
            print("poped",temp.data)
            self.top=temp.next
            temp=None
    def reverse(self):
        temp=self.top
        while temp:
            st.push(Node(temp.data))
            temp=temp.next
    def printit(self):
        temp=self.top
        print("elements")
        while temp:
            print(temp.data)
            temp=temp.next
s=stack()
st=stack()
s.push(Node(6))
s.push(Node(9))
s.push(Node(3))
s.push(Node(4))
s.push(Node(67)) 
s.printit()
s.pop()
s.printit()
s.reverse()
st.printit()
            
        