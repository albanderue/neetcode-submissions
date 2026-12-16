# Definition for a pair.
class Pair:
    def __init__(self, key: int, value: str):
        self.key = key
        self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        L = pairs
        sorted_list = []
        for i in range(len(pairs)):
            if i == 0:
                sorted_list.append(L.copy())
                continue
            for j in range(i):
                a = 0
                if L[j].key > L[i].key:
                    a = L[i]
                    L.pop(i)
                    L.insert(j, a)
            sorted_list.append(L.copy())
        return sorted_list
