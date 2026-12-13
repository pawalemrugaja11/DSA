class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

head = None
tail = None

for data in [10, 20, 30]:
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

key = int(input("Enter element to search: "))

temp = head
pos = 1
found = False

if head is not None:
    while True:
        if temp.data == key:
            print("Element found at position", pos)
            found = True
            break

        temp = temp.next
        pos += 1

        if temp == head:
            break

if not found:
    print("Element not found")
