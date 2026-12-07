class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [0]* n

        for i in range(n):
            val = 0
            for j in range(i):
                if nums[j] < nums[i]:
                    val = max(dp[j], val)
            
            dp[i] = val + 1
        
        return max(dp)
