class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        pq = [(grid[0][0], 0, 0)]
        dirs = ((0, -1), (0, 1), (-1, 0), (1, 0))
        vis = set()
        while pq:
            cur, r, c = heapq.heappop(pq)
            if r == n - 1 and c == n - 1:
                return cur
            if (r, c) in vis: continue
            vis.add((r, c))
            for i in range(4):
                nr, nc = r + dirs[i][0], c + dirs[i][1]
                if (0 <= nr < n and 0 <= nc < n):
                    heapq.heappush(pq, (max(grid[nr][nc], cur), nr, nc))
        return -1