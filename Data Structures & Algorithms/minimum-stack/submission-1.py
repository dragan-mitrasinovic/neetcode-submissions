class MinStack:

    def __init__(self):
        self.stack = [] # (value, curr_min)

    def push(self, val: int) -> None:
        next_min = min(self.stack[-1][1], val) if self.stack else val
        self.stack.append((val, next_min))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]
