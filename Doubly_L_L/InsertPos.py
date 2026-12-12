class Node:
    def __init__(self, data):
        self.prev = None
        self.data = data
        self.next = None

head = Node(10)
head.next = Node(30)
head.next.prev = head

new_node = Node(20)
temp = head

while temp.data != 10:
    temp = temp.next

new_node.next = temp.next
new_node.prev = temp
temp.next.prev = new_node
temp.next = new_node

temp = head
while temp:
    print(temp.data, end=" <-> ")
    temp = temp.next
