class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow, fast = nums[0], nums[nums[0]]
        while slow != fast:
            slow = nums[slow]
            fast = nums[nums[fast]]
        a = 0
        c = fast
        while a != c:
            a = nums[a]
            c = nums[c]
        return c
        
        