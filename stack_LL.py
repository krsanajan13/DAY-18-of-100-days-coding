class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class Stack:
    def __init__(self):
        self.top = None  

    def push(self, val):
        new_node = Node(val)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.top is None:
            print("Stack Underflow")
            return None
        popped = self.top.val
        self.top = self.top.next
        return popped

    def peek(self):
        if self.top:
            return self.top.val
        return None

    def is_empty(self):
        return self.top is None

    def display(self):
        current = self.top
        while current:
            print(current.val, end=" -> ")
            current = current.next
        print("None")


s = Stack()
s.push(10)
s.push(20)
s.push(30)
s.display()
print(s.pop())
print(s.peek())
