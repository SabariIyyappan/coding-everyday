class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        cache = {}

        def backtrack(i, amt):
            if amt == 0:
                return 0

            if i < 0:
                return float('inf')

            if (i, amt) in cache:
                return cache[(i, amt)]

            if coins[i] > amt:
                cache[(i, amt)] = backtrack(i - 1, amt)
                return cache[(i, amt)]

            skip = backtrack(i - 1, amt)
            include = backtrack(i, amt - coins[i]) + 1

            cache[(i, amt)] = min(skip, include)

            return cache[(i, amt)]

        result = backtrack(len(coins) - 1, amount)

        return result if result != float('inf') else -1