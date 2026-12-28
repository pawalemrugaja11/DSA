class Node:
    def __init__(self,data,priority):
        self.data=data
        self.priority=priority
        self.next=None


class PQ:

    def  __init__(self):
        self.front=None

    def enqueue(self,new_node):
        if self.front is None:
            self.front=new_node

        elif self.front.priority > new_node.priority:
            new_node.next=self.front
            self.front=new_node

        else:
            temp=self.front
            while temp.next is not None:
                if new_node.priority<=temp.next.priority:
                    break

                temp=temp.next
            new_node.next=temp.next    
            temp.next=new_node

    def dequeue(self):
        if self.front is None:
            print("queue is empty")
        else:
            self.front=self.front.next

    def display(self):
        if self.front is None:
            print("queue is empty ")
        else:
            temp=self.front
            while temp is not None:
                print(temp.data,end=" ")
                temp=temp.next
            print()


pq=PQ()
pq.enqueue(Node(10,3))
pq.enqueue(Node(30,5))
pq.enqueue(Node(17,2))
pq.enqueue(Node(12,1))
pq.enqueue(Node(67,9))
pq.enqueue(Node(65,8))
pq.enqueue(Node(99,4))
pq.enqueue(Node(33,9))

print("queue : ")
pq.display()
print("after dequeue")
pq.dequeue()
pq.display()
