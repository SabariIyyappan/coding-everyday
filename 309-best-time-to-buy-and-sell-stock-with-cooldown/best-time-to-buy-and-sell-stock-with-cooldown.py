class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        
        dp = {} # key = (i, buying): value = maxprofit

        def dfs(i, buying):
            if i >= len(prices):
                return 0
            
            if (i, buying) in dp:
                return dp[(i, buying)]
            
            if buying:
                buy = - prices[i] + dfs(i+1, False)
                skip = dfs(i+1, buying)
                dp[(i, buying)] = max(buy, skip)
            else:
                sell = prices[i] + dfs(i+2, True)
                skip = dfs(i+1, buying)
                dp[(i, buying)] = max(sell, skip)
            
            return dp[(i, buying)]
        
        return dfs(0, True)