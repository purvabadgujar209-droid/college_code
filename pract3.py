class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
class bst :
    def __init__(self):
        self.root=None
    def insert(self,new_node):
        if self.root is None:
            self.root=new_node
        else:
            temp=self.root
            while True:
                if new_node.data<temp.data:
                    if temp.left is None:
                        temp.left=new_node
                        return
                    else:
                        temp=temp.left
                else:
                    if temp.right is None:
                        temp.right=new_node
                        return
                    else:
                        temp=temp.right
    def inorder(self,rt):
        if rt is None:
            return rt
        
            
        self.inorder(rt.left)
        print(rt.data,end=" ")
        self.inorder(rt.right)
    def search(self,key):
        temp=self.root
        while temp:
            if temp.data==key:
                return True
            elif key>temp.data:
                temp=temp.right
            else:
                temp=temp.left
        return False    
    def findminmax(self,rt):
        temp=rt
        while temp.left:
            temp=temp.left
        print("min",temp.data)
        temp=rt
        while temp.right:
            temp=temp.right
        print('max',temp.data)
    def delete(self,rt,val):
        if rt is None:
            return rt
        if val<rt.data:
           rt.left=self.delete(rt.left,val)
        elif val>rt.data:
            rt.right=self.delete(rt.right,val)
            
        else:
            if rt.left is None:
                temp=rt.right
            if rt.right is None:
                temp=rt.left
            succ=self.get_successor(rt)
            rt.data=succ.data
            rt.right=self.delete(rt.right, succ.data)
        return rt
    def get_successor(self, temp):
        temp=temp.right
        while temp.left is not None:
            temp=temp.left
        return temp   
                    
      
       
s=bst()
s.insert(Node(9))
s.insert(Node(3))
s.insert(Node(4))
s.insert(Node(5))

s.inorder(s.root)

s.findminmax(s.root)

print("del")
s.delete(s.root,6)


if s.search(4):
    print("found")
else:
    print("not")
