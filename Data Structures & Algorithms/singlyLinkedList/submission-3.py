class LinkedList:
    
    def __init__(self):
        self.liste = []
    
    def get(self, index: int) -> int:
        if index < 0 or index >= len(self.liste):
            return -1
        return self.liste[index]

    def insertHead(self, val: int) -> None:
        self.liste.insert(0, val)

    def insertTail(self, val: int) -> None:
        self.liste.append(val)

    def remove(self, index: int) -> bool:
        if index < 0 or index >= len(self.liste):
            return False
        self.liste.pop(index)
        return True

    def getValues(self) -> List[int]:
        return self.liste
