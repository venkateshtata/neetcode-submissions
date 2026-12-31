class MinStack:

    def __init__(self):
        self.stack = []


    def push(self, val: int) -> None:
        if self.stack:
            current_min = min(self.stack[-1][1], val)
        else:
            current_min = val
            
        self.stack.append((val, current_min))
        

    def pop(self) -> None:
        self.stack.pop()
        

    def top(self) -> int:
        return self.stack[-1][0]
        

    def getMin(self) -> int:
        return self.stack[-1][-1]
        
