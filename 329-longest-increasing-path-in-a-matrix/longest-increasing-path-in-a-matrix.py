class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        m, n = len(matrix), len(matrix[0])
        dp = [[0] * n for _ in range(m)]
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        def dfs(r, c):
            if dp[r][c] != 0:
                return dp[r][c]
            
            maxi = 0

            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if 0 <= nr < m and 0 <= nc < n and matrix[nr][nc] > matrix[r][c]:
                    maxi = max(maxi, dfs(nr, nc))
            
            maxi += 1
            dp[r][c] = maxi
            
            return maxi
        
        res = 0
        
        for r in range(m):
            for c in range(n):
                res = max(res, dfs(r, c))

        return res