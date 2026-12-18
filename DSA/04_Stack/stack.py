# Stack implementation 

class Stack:
    def __init__(self):
        self.stack = []
    
    def is_empty(self):
        if len(self.stack) == 0:
            return True
        return False
    
    def push(self, item):
        self.stack.append(item)
    
    def pop(self):
        if not self.is_empty():
            return self.stack.pop()
        return None
    
    def peek(self):
        if not self.is_empty():
            return self.stack[-1]
        return None
    
    def __str__(self):
        return str(self.stack)
    
S = Stack()
S.push(10)
print(S)
S.push(20)
print(S)
S.push(30)
print(S)
S.push(40)
print(S)
print(S.pop())
print(S)
print(S.peek())
print(S)
print(S.pop())
print(S)