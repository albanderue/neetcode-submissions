class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max = 0
        indice = 0
        for i in range(len(heights)-1):
            for j in range(i+1, len(heights)):
                if heights[i] > heights[j]:
                    size = heights[j]*(j - i)
                    if size > max:
                        max = size
                else:
                    size = heights[i]*(j - i)
                    if size > max:
                        max = size
        return max
        