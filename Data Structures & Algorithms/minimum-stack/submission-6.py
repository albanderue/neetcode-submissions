class MinStack:

    def __init__(self):
        self.elements = []

    def push(self, val: int) -> None:
        self.elements.append(val)
        return self.elements

    def pop(self) -> None:
        return self.elements.pop()

    def top(self) -> int:
        return self.elements[-1]

    def getMin(self) -> int:
        return min(self.elements)
