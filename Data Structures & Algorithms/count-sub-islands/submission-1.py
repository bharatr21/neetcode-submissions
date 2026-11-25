sys.setrecursionlimit(300000)

def valid(m, n, r, c):
    return (0 <= r < m) and (0 <= c < n)

def dfs(grid1, grid2, m, n, r, c, vis):
    dirs = ((1, 0), (0, 1), (-1, 0), (0, -1))
    vis.add((r, c))
    is_sub = (grid1[r][c] == 1)
    for i in range(4):
        nr, nc = r + dirs[i][0], c + dirs[i][1]
        if valid(m, n, nr, nc) and grid2[nr][nc] == 1 and (nr, nc) not in vis:
            if not dfs(grid1, grid2, m, n, nr, nc, vis):
                is_sub = False
    return is_sub

class Solution:
    def countSubIslands(self, grid1: List[List[int]], grid2: List[List[int]]) -> int:
        m, n = len(grid2), len(grid2[0])
        ans = 0
        vis = set()
        for r in range(m):
            for c in range(n):
                if grid2[r][c] == 1 and (r, c) not in vis:
                    if dfs(grid1, grid2, m, n, r, c, vis):
                        ans += 1
        return ans