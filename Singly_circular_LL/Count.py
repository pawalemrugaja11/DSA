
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

count = 0
temp = head

while True:
    count += 1
    temp = temp.next
    if temp == head:
        break

print("Total Nodes:", count)
