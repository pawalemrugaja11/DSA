class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

head = None
tail = None

for data in [10, 20]:
    new = Node(data)

    if head is None:
        head = tail = new
        new.next = new
        new.prev = new
    else:
        new.prev = tail
        new.next = head
        tail.next = new
        head.prev = new
        tail = new

new = Node(30)

if head is None:
    head = tail = new
    new.next = new
    new.prev = new
else:
    new.prev = tail
    new.next = head
    tail.next = new
    head.prev = new
    tail = new

print("Inserted at end")
