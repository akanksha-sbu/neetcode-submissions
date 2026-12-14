class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        min_so_far = val
        if self.stack:
            min_so_far = min(min_so_far, self.stack[-1][1])
        self.stack.append([val, min_so_far])

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]
