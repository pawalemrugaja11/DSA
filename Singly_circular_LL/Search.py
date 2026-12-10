
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

head = Node(10)
second = Node(20)
third = Node(30)

head.next = second
second.next = third
third.next = head

key = 20
temp = head
found = False

while True:
    if temp.data == key:
        found = True
        break

    temp = temp.next
    if temp == head:
        break

if found:
    print("Element Found")
else:
    print("Element Not Found")
  
