class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        left, right = 0, n-1

        while left < right: 
            k = (left+right)//2
            if nums[k] > nums[right]:
                left = k + 1
            else:
                right = k
        
        rotation = left
        print(rotation)
        left, right = 0, n-1

        while left <= right:
            mid = (left + right)//2
            value = (mid+rotation)%n
            if nums[value] == target:
                return value
            elif nums[value] < target:
                left = mid+1
            else:
                right = mid-1

        return -1

            