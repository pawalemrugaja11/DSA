class Node:
    def __init__(self,value):
        self.data=value
        self.prev=None
        self.next=None


class DoublyLinkedList:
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
            new_node.prev=temp

    def delete(self):
        if self.head is None:
            print("List is Empty")

        else:
            self.head=self.head.next

            if self.head is not None:
                self.head.prev=None

    def display(self):
        if self.head is None:
            print("List is Empty")

        else:
            temp=self.head

            while temp is not None:
                print(temp.data,end=" ")
                temp=temp.next

            print()


d=DoublyLinkedList()

d.insert(Node(10))
d.insert(Node(20))
d.insert(Node(30))
d.insert(Node(40))

d.display()

d.delete()
d.display()

