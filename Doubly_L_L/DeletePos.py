class Node:
    def __init__(self, data):
        self.prev = None
        self.data = data
        self.next = None

head = Node(10)
head.next = Node(20)
head.next.prev = head
head.next.next = Node(30)
head.next.next.prev = head.next

temp = head.next

temp.prev.next = temp.next
temp.next.prev = temp.prev

temp = head
while temp:
    print(temp.data, end=" <-> ")
    temp = temp.next
