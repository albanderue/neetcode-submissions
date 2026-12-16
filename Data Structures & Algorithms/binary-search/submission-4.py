class Solution:
    def search(self, nums: List[int], target: int) -> int:
        out = -1
        for i, j in enumerate(nums):
            if j == target:
                return i
            if j > target:
                return out
        return out
        