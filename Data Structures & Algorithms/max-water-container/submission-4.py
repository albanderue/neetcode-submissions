class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxi = 0
        for i in range(len(heights)):
            j = len(heights) - 1
            while j > i:
                size = min(heights[i], heights[j])*(j-i)
                maxi = max(size, maxi)
                if heights[i] > heights[j]:
                    j -=1
                else:
                    i +=1
        return maxi
        