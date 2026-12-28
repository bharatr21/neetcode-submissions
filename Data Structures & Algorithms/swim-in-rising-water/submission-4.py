class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        vis = set()
        pq = [(grid[0][0], 0, 0)]
        heapq.heapify(pq)
        dirs = ((0, -1), (0, 1), (-1, 0), (1, 0))
        while pq:
            cur, r, c = heapq.heappop(pq)
            if (r, c) in vis: continue
            vis.add((r, c))
            if r == n - 1 and c == n - 1:
                return cur
            for i in range(4):
                nr, nc = r + dirs[i][0], c + dirs[i][1]
                if (0 <= nr < n and 0 <= nc < n) and (nr, nc) not in vis:
                    heapq.heappush(pq, (max(grid[nr][nc], cur), nr, nc))
