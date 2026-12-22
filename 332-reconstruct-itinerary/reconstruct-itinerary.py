from collections import defaultdict

class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        
        adjList = defaultdict(list)

        tickets.sort(reverse = True)

        for src, dst in tickets:
            adjList[src].append(dst)
        

        res = []

        def dfs(airport):
            while adjList[airport]:
                node = adjList[airport].pop()
                dfs(node)
            res.append(airport)
        
        dfs("JFK")

        return res[::-1]


