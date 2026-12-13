class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

head = None
tail = None

for data in [10, 20, 40]:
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

data = int(input("Enter data: "))
pos = int(input("Enter position: "))
new = Node(data)

if pos == 1:
    if head is None:
        head = tail = new
        new.next = new
        new.prev = new
    else:
        new.next = head
        new.prev = tail
        head.prev = new
        tail.next = new
        head = new
else:
    temp = head
    i = 1

    while i < pos - 1 and temp != tail:
        temp = temp.next
        i += 1

    if temp == tail and i != pos - 1:
        print("Invalid position")
    else:
        new.next = temp.next
        new.prev = temp
        temp.next.prev = new
        temp.next = new

        if temp == tail:
            tail = new

print("Insertion completed")
