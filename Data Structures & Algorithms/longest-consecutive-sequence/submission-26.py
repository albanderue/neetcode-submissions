class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        from typing import List

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Projection de X dans S (Hash Set)
        ensemble_nums = set(nums) 
        longueur_maximale = 0
        
        for x in ensemble_nums:
            # Condition sine qua non : x doit être la racine d'une séquence
            if (x - 1) not in ensemble_nums:
                y = x + 1
                
                # Parcours de la composante connexe
                while y in ensemble_nums:
                    y += 1
                    
                # Le delta y - x définit le cardinal de la sous-séquence
                longueur_maximale = max(longueur_maximale, y - x)
                
        return longueur_maximale
        
        