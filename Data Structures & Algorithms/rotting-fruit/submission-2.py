class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        res = 0
        q = deque()
        fresh = 0
        vis = [[False for _ in range(n)] for _ in range(m)]
        dirs = ((0, 1), (0, -1), (1, 0), (-1, 0))
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 2:
                    vis[r][c] = True
                    q.append((r, c, 0))
                elif grid[r][c] == 1:
                    fresh += 1

        while fresh > 0 and q:
            r, c, time = q.popleft()
            for i in range(4):
                nr, nc = r + dirs[i][0], c + dirs[i][1]
                if (0 <= nr < m and 0 <= nc < n) and not vis[nr][nc] and grid[nr][nc] == 1:
                    fresh -= 1
                    vis[nr][nc] = True
                    res = max(res, time + 1)
                    q.append((nr, nc, time + 1))
            
        return res if (fresh == 0) else -1
