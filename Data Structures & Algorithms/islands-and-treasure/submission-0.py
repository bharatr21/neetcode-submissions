class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = (1 << 31) - 1
        q = deque()
        land = 0
        m, n = len(grid), len(grid[0])
        dirs = ((0, 1), (0, -1), (1, 0), (-1, 0))
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 0:
                    q.append((r, c, 0))
                elif grid[r][c] == INF:
                    land += 1
                
        while land > 0 and q:
            r, c, dist = q.popleft()
            for i in range(4):
                nr, nc = r + dirs[i][0], c + dirs[i][1]
                if (0 <= nr < m and 0 <= nc < n) and grid[nr][nc] == INF:
                    grid[nr][nc] = dist + 1
                    q.append((nr, nc, dist+1))