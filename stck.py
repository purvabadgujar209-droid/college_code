class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Stack:
    def __init__(self):
        self.top = None
    def isempty(self):
        return self.top is None
    def maxcap(self,maxvalue):
        count=0
        temp=self.top
        while temp:
            count=count+1
            temp=temp.next
        return count<maxvalue
    def push(self,new_node):
        if self.maxcap(5):
            new_node.next=self.top
            self.top=new_node
        else:
            print("oberlosded")
    def pop(self):
        if self.isempty():
            print("stcak is empty")
        else:    
            temp=self.top
            print("Poped",temp.data)
            self.top=self.top.next
            temp=None
    def reverse(self):
        temp=self.top
        print("Reverse")
        while temp:
           
            st.push(Node(temp.data))
            temp=temp.next
            
    def print(self):
        temp=self.top
        while temp:
            print(temp.data)
            temp=temp.next
    

s=Stack()
st=Stack()
s.push(Node(40))            
s.push(Node(10))  
s.push(Node(43))  
s.push(Node(20))  
s.push(Node(6))  
s.push(Node(98)) 
s.print()
s.pop()
s.print()
s.reverse()

st.print()