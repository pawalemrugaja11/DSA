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

    def delete_position(self, pos):
        if pos == 1:
            self.head = self.head.next
        else:
            temp = self.head
            for i in range(pos - 2):
                temp = temp.next

            temp.next = temp.next.next

    def display(self):
        temp = self.head
        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("NULL")

ll = LinkedList()
ll.create()

pos = int(input("Enter position to delete: "))
ll.delete_position(pos)
ll.display()
