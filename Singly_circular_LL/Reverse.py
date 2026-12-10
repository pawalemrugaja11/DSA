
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

prev = None
current = head
last = head

while last.next != head:
    last = last.next

while True:
    next_node = current.next
    current.next = prev
    prev = current
    current = next_node

    if current == head:
        break

head.next = prev
head = prev

temp = head
while True:
    print(temp.data, end=" -> ")
    temp = temp.next
    if temp == head:
        break
print("Head")
