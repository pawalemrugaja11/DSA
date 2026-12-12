class Node:
    def __init__(self, data):
        self.prev = None
        self.data = data
        self.next = None

head = Node(10)
head.next = Node(20)
head.next.prev = head

new_node = Node(30)
temp = head

while temp.next:
    temp = temp.next

temp.next = new_node
new_node.prev = temp

temp = head
while temp:
    print(temp.data, end=" <-> ")
    temp = temp.next
