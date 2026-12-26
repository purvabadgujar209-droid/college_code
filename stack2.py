class Node:
     def __init__(self,data):
        self.data=data
        self.next=None
class Stack:
    def __init__(self):
        self.top=None
    def isEmpty(self):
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
        
    def pop(self):
        if self.isEmpty():
            print("stack is empty")
        else:
            temp=self.top
            print("Poped",temp.data)
            self.top=temp.next
            temp=None
    def reverse(self):
        temp=self.top
        
        while temp:
            st.push(Node(temp.data))
            temp=temp.next
                
    def printit(self):
        temp=self.top
        print("Element")
        while temp:
            print(temp.data)
            temp=temp.next
            
    
s=Stack()
st=Stack()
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