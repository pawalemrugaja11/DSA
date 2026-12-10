
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

head = Node(10)
second = Node(30)
head.next = second
second.next = head

new = Node(20)
temp = head

temp = temp.next
new.next = temp
head.next = new

temp = head
while True:
    print(temp.data, end=" -> ")
    temp = temp.next
    if temp == head:
        break
print("Head")
