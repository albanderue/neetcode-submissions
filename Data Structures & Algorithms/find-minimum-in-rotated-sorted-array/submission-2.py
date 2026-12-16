class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]

        left, right = 0, n-1

        if nums[left] < nums[right]:
            return nums[0]
            
        index = int((right+left)/2)
        while nums[left] != nums[right]:
            if nums[index] > nums[left]:
                left = index
            else:
                right = index
            index = int((right+left)/2)
        return nums[left+1]
