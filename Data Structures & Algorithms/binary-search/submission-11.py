class Solution:
    def search(self, nums: List[int], target: int) -> int:
        liste = [i for i in nums if i <=target]
        if len(liste) > 0:
            if liste[-1] == target:
                return len(liste) - 1
            else:
                return -1
        else:
            return -1
        