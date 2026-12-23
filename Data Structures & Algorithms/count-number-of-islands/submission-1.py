class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])
        res = 0
        vis = [[False for _ in range(n)] for _ in range(m)]
        dirs = ((0, 1), (0, -1), (-1, 0), (1, 0))
        def dfs(r: int, c: int):
            vis[r][c] = True
            for i in range(4):
                nr, nc = r + dirs[i][0], c + dirs[i][1]
                if (0 <= nr < m and 0 <= nc < n) and grid[nr][nc] == '1' and not vis[nr][nc]:
                    dfs(nr, nc)
        
        for r in range(m):
            for c in range(n):
                if grid[r][c] == '1' and not vis[r][c]:
                    res += 1
                    dfs(r, c)

        return res