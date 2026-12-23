class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        l = len(word)
        m, n = len(board), len(board[0])
        dirs = ((0, 1), (0, -1), (-1, 0), (1, 0))
        vis = [[False for _ in range(n)] for _ in range(m)]
        def solve(i, r, c, word):
            if (0 <= r < m) and (0 <= c < n) and not vis[r][c] and board[r][c] == word[i]:
                vis[r][c] = True
                if i == l - 1:
                    return True
                for j in range(4):
                    nr, nc = r + dirs[j][0], c + dirs[j][1]
                    if solve(i + 1, nr, nc, word):
                        return True
                vis[r][c] = False

            return False

        for r in range(m):
            for c in range(n):
                    if solve(0, r, c, word):
                        return True

        return False