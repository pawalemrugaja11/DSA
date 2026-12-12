class Node:
    def __init__(self, data):
        self.prev = None
        self.data = data
        self.next = None

head = Node(20)
head.next = Node(30)
head.next.prev = head

new_node = Node(10)
new_node.next = head
head.prev = new_node
head = new_node

temp = head
while temp:
    print(temp.data, end=" <-> ")
    temp = temp.next
