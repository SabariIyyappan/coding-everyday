class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        

        fast, slow = 0, 0

        while fast != slow or slow == 0:
            fast = nums[nums[fast]]
            slow = nums[slow]
        
        slow = 0

        while fast != slow:
            fast = nums[fast]
            slow = nums[slow]
        
        return fast

        
