size = 5
queue = [None] * size

front = -1
rear = -1

def enqueue(value):
    global front, rear

    if (rear + 1) % size == front:
        print("Queue Full")
    elif front == -1:
        front = rear = 0
        queue[rear] = value
    else:
        rear = (rear + 1) % size
        queue[rear] = value

def display():
    i = front

    if front == -1:
        print("Queue Empty")
        return

    while True:
        print(queue[i])
        if i == rear:
            break
        i = (i + 1) % size

enqueue(10)
enqueue(20)
enqueue(30)

display()
