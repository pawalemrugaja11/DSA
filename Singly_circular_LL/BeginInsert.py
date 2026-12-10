
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

head = Node(20)
head.next = head

new = Node(10)
temp = head

while temp.next != head:
    temp = temp.next

new.next = head
temp.next = new
head = new

temp = head
while True:
    print(temp.data, end=" -> ")
    temp = temp.next
    if temp == head:
        break
print("Head")
