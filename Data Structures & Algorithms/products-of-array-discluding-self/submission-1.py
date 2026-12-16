class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        L = []
        for i in range(len(nums)):
            indice = i
            a = 1
            for j in range(len(nums)):
                if j != indice:
                    a = a*nums[j]
            L.append(a)
        return L
            
                