class Node:
    def __init__(self,value):
        self.data=value
        self.next=None


class LinkedList:
    def __init__(self):
        self.head=None

    def insert(self,new_node):
        if self.head is None:
            self.head=new_node

        else:
            temp=self.head

            while temp.next is not None:
                temp=temp.next

            temp.next=new_node

    def delete(self):
        if self.head is None:
            print("List is Empty")

        else:
            self.head=self.head.next

    def display(self):
        if self.head is None:
            print("List is Empty")

        else:
            temp=self.head

            while temp is not None:
                print(temp.data,end=" ")
                temp=temp.next

            print()


l=LinkedList()

l.insert(Node(10))
l.insert(Node(20))
l.insert(Node(30))
l.insert(Node(40))
l.insert(Node(50))
l.insert(Node(60))

l.display()

l.delete()
l.display()

