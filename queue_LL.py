class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, val):
        new_node = Node(val)
        if self.rear is None:
            self.front = self.rear = new_node
            return
        self.rear.next = new_node
        self.rear = new_node

    def dequeue(self):
        if self.front is None:
            print("Queue Underflow")
            return None
        dequeued = self.front.val
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        return dequeued

    def peek(self):
        if self.front:
            return self.front.val
        return None

    def is_empty(self):
        return self.front is None

    def display(self):
        current = self.front
        while current:
            print(current.val, end=" -> ")
            current = current.next
        print("None")


q = Queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.display()
print(q.dequeue())
print(q.peek())
