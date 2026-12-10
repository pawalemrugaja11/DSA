
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

head = Node(10)
head.next = head

new = Node(20)
temp = head

while temp.next != head:
    temp = temp.next

temp.next = new
new.next = head

temp = head
while True:
    print(temp.data, end=" -> ")
    temp = temp.next
    if temp == head:
        break
print("Head")
