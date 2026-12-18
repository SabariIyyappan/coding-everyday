class Solution:
    def maxCoins(self, nums: list[int]) -> int:
        
        n = len(nums)
        dp = [[-1]*n for _ in range(n)]

        def dfs(l, r):
            if l > r:
                return 0

            if dp[l][r] != -1:
                return dp[l][r]
            
            left = nums[l-1] if l > 0 else 1
            right = nums[r+1] if r < n-1 else 1
            coins = 0
            for i in range(l, r+1):
                leftSubarray = dfs(l, i-1)
                rightSubarray = dfs(i+1, r)
                coins = max(coins, (left * nums[i] * right) + leftSubarray + rightSubarray)
            
            dp[l][r] = coins

            return coins

        return dfs(0, n-1)