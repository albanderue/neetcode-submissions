class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        L = [1 for i in nums]
        produit_droite = 1
        produit_gauche = 1

        for i in range(n):
            L[i] *= produit_gauche
            produit_gauche *= nums[i]
        
        for i in range(n-1, -1, -1):
            L[i] *= produit_droite
            produit_droite *= nums[i]
        
        return L
                