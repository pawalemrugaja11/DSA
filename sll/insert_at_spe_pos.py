class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def create(self):
        n = int(input("Enter number of nodes: "))
        for i in range(n):
            data = int(input("Enter data: "))
            newnode = Node(data)

            if self.head is None:
                self.head = newnode
            else:
                temp = self.head
                while temp.next is not None:
                    temp = temp.next
                temp.next = newnode

    def insert_position(self, data, pos):
        newnode = Node(data)

        if pos == 1:
            newnode.next = self.head
            self.head = newnode
        else:
            temp = self.head
            for i in range(pos - 2):
                temp = temp.next

            newnode.next = temp.next
            temp.next = newnode

    def display(self):
        temp = self.head
        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("NULL")

ll = LinkedList()
ll.create()

data = int(input("Enter data to insert: "))
pos = int(input("Enter position: "))

ll.insert_position(data, pos)
ll.display()
