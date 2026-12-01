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

    def count(self):
        temp = self.head
        c = 0

        while temp is not None:
            c = c + 1
            temp = temp.next

        print("Total nodes:", c)

ll = LinkedList()
ll.create()
ll.count()
