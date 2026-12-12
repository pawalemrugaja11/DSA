class Node:
    def __init__(self, data):
        self.prev = None
        self.data = data
        self.next = None

head = Node(10)
head.next = Node(20)
head.next.prev = head

temp = head

while temp.next:
    temp = temp.next

temp.prev.next = None

temp = head
while temp:
    print(temp.data, end=" <-> ")
    temp = temp.next
