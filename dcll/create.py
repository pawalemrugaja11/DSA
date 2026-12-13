class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

head = None
tail = None

n = int(input("Enter number of nodes: "))

for i in range(n):
    data = int(input("Enter data: "))
    new = Node(data)

    if head is None:
        head = tail = new
        head.next = head
        head.prev = head
    else:
        new.prev = tail
        new.next = head
        tail.next = new
        head.prev = new
        tail = new

print("List created successfully")
