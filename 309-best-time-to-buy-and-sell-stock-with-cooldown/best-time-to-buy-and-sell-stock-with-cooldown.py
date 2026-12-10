class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        dp = [0]*n

        for i in range(n-1, -1, -1):
            max_profit = dp[i+1] if i+1 < n else 0
            for j in range(i+1, n):   
                extra = dp[j+2] if j+2 < n else 0
                max_profit = max(((prices[j] - prices[i]) + extra), max_profit)
        
            dp[i] = max_profit
        
        return dp[0]