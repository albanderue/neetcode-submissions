class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        paires_triees = sorted(zip(position, speed))
        position = [p for p, v in paires_triees]
        speed = [v for p, v in paires_triees]
        
        i = len(position) - 1
        count_group = 0
        
        while i >= 0:
            count_group += 1 
            x, X = position[i], speed[i]
            
            for j in range(i - 1, -1, -1):
                y, Y = position[j], speed[j]
                
                temps_leader = (target - x) / X
                temps_suiveur = (target - y) / Y
                
                if temps_suiveur <= temps_leader:
                    position.pop(j)
                    speed.pop(j)
                    i -= 1
                    
            i -= 1
            
        return count_group







            