class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Stack:
    def __init__(self):
        self.top=None
    def push(self,new_node):
        if self.top is None:
            self.top=new_node
        else:
            new_node.next=self.top
            self.top=new_node

    def pop(self):
        if self.push is None:
            print("stack is empty ")
        else:
            self.top=self.top.next

    def display(self):
        temp=self.top
        while temp is not None:
            print(temp.data,end=" ")
            temp=temp.next
        print()

s=Stack()
s.push(Node(10))                                                
s.push(Node(20))                                                
s.push(Node(30))                                                
s.push(Node(40))                                                
s.push(Node(50))                                                
s.push(Node(60)) 

s.display()
s.pop()
s.display()
