class MinStack:

    def __init__(self):
        self.stack = []  # each item is (value, min_so_far), min_so_far is the smallest value in the stack at or below that element.

    def push(self, val: int) -> None:
        # Check to see if the current value is smaller than our min_so_far
        # But if our stack is empty we'd get an index out of bounds error
        current_min = min(val, self.stack[-1][1]) if self.stack else val
        self.stack.append((val, current_min))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]