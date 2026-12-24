class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        res = 0
        vis = [[False for _ in range(n)] for _ in range(m)]
        dirs = ((0, 1), (0, -1), (1, 0), (-1, 0))
        area = 0
        def dfs(r, c):
            if not (0 <= r < m and 0 <= c < n) or vis[r][c] or grid[r][c] != 1:
                return 0
            vis[r][c] = True
            return 1 + dfs(r+1, c) + dfs(r, c+1) + dfs(r-1, c) + dfs(r, c-1)
        for r in range(m):
            for c in range(n):
                if grid[r][c] and not vis[r][c]:
                    res = max(res, dfs(r, c))
    
        return res
