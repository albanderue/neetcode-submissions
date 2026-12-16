class MinStack:

    def __init__(self):
        self.elements = []
        self.minStack = []

    def push(self, val: int) -> None:
        self.elements.append(val)
        val = min(val, self.minStack[-1] if self.minStack else val)
        self.minStack.append(val) # on crée la liste les min au fur et à mesure pour ne pas parcourir toute la liste une fois qu'on cherche le min

    def pop(self) -> None:
        self.elements.pop()
        self.minStack.pop()

    def top(self) -> int:
        return self.elements[-1]

    def getMin(self) -> int:
        return self.minStack[-1]
