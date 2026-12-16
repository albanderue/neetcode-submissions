class Solution:
    def trap(self, height: List[int]) -> int:
        water = 0
        water_i = []
        height.insert(0, float('-inf'))
        height.append(float('-inf'))
        for i in range(len(height)-2):
            if i == 0 or i == 1:
                continue
            if i == len(height) - 1 or i == len(height) - 2:
                continue
            j = i - 1
            r = i + 1
            max_r, indice_r = height[r], r
            max_j, indice_j = height[j], j
            while r < len(height) - 1:
                if height[r+1] > height[indice_r]:
                    max_r = height[r+1]
                    indice_r = r + 1
                r += 1       
            while j > 0:
                if height[j-1] > height[indice_j]:
                    max_j = height[j-1]
                    indice_j = j - 1
                j -= 1
            water_i.append(max(min(height[indice_r], height[indice_j]) - height[i], 0))
        water = sum(water_i)
        return water
            
            