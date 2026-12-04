from collections import defaultdict

class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        flight_map = defaultdict(list)

        for f, t, cost in flights:
            flight_map[f].append((t, cost))
        
        prices = [float('inf')]* (n)
        prices[src] = 0

        for _ in range(k+1):
            temp = prices[:]
            for f, lst in flight_map.items():
                for t, cost in lst:
                    temp[t] = min(temp[t], cost + prices[f])
            
            prices = temp
        
        return prices[dst] if prices[dst] != float('inf') else -1


