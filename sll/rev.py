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

    def reverse(self):
        prev = None
        temp = self.head

        while temp is not None:
            nextnode = temp.next
            temp.next = prev
            prev = temp
            temp = nextnode

        self.head = prev

    def display(self):
        temp = self.head
        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("NULL")

ll = LinkedList()
ll.create()

print("Original Linked List:")
ll.display()

ll.reverse()

print("Reversed Linked List:")
ll.display()
