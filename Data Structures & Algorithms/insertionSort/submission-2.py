# Definition for a pair.
class Pair:
    def __init__(self, key: int, value: str):
        self.key = key
        self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        sorted_list = []
        for i in range(len(pairs)):
            if i == 0:
                sorted_list.append(pairs.copy())
                continue
            for j in range(i):
                if pairs[j].key > pairs[i].key:
                    a = pairs[i]
                    pairs.pop(i)
                    pairs.insert(j, a)
            sorted_list.append(pairs.copy())
        return sorted_list
