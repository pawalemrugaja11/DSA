class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class LQ:
    def __init__(self):
        self.front=None
        self.rear=None
    def enqueue(self,new_node):
        if self.front is None:
            self.front=new_node
            self.rear=new_node
        else:
            self.rear.next=new_node
            self.rear=new_node
    def dequeue(self):
        if self.front is None:
            print(" queue is emptyb: ")
        else:
            self.front=self.front.next
            if self.front is None:
                self.rear=None

    def display(self):
        temp=self.front
        while temp is not None:
            print(temp.data,end=" ")
            temp=temp.next
        print()

l=LQ()
l.enqueue(Node(10))                       
l.enqueue(Node(20))                       
l.enqueue(Node(50))                       
l.enqueue(Node(60))                       
l.enqueue(Node(30))                       
l.enqueue(Node(40))                       

l.display()

l.dequeue()

l.display()
