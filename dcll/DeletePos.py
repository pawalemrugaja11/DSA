class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

head = None
tail = None

for data in [10, 20, 30, 40]:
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

pos = int(input("Enter position: "))

if head is None:
    print("List is empty")
else:
    temp = head
    i = 1

    while i < pos and temp != tail:
        temp = temp.next
        i += 1

    if pos < 1 or i != pos:
        print("Invalid position")
    elif head == tail:
        head = tail = None
    elif temp == head:
        head = head.next
        head.prev = tail
        tail.next = head
    elif temp == tail:
        tail = tail.prev
        tail.next = head
        head.prev = tail
    else:
        temp.prev.next = temp.next
        temp.next.prev = temp.prev

    print("Deletion completed")
