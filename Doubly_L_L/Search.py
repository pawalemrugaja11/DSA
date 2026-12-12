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

key = 20
temp = head
found = False

while temp:
    if temp.data == key:
        found = True
        break
    temp = temp.next

if found:
    print("Element Found")
else:
    print("Element Not Found")
