class MyQueue:

    def __init__(self):
        self.list = []  
        self.head = []


    def push(self, x: int) -> None:
        self.list.append(x)
        
    def pop(self) -> int:
        while self.list: 
            self.head.append(self.list.pop())
        r = self.head.pop()
        while self.head: 
            self.list.append(self.head.pop())
        return r

    def peek(self) -> int:
        while self.list: 
            self.head.append(self.list.pop())
        r = self.head[-1]
        while self.head: 
            self.list.append(self.head.pop())
        return r
    def empty(self) -> bool:
        return len(self.list) ==0 


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()