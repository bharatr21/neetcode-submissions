class Solution:
    def valid(self, board, r, c) -> bool:
        m, n = len(board), len(board[0])
        return (0 <= r < m) and (0 <= c < n)

    def exist(self, board: List[List[str]], word: str) -> bool:
        l = len(word)
        m, n = len(board), len(board[0])
        inter = ""
        dirs = ((0, 1), (0, -1), (-1, 0), (1, 0))
        vis = [[False for _ in range(n)] for _ in range(m)]
        def solve(inter, r, c, word):
            if inter == word:
                return True
            i = len(inter)
            if i >= l:
                return False
            for j in range(4):
                nr, nc = r + dirs[j][0], c + dirs[j][1]
                if self.valid(board, nr, nc) and not vis[nr][nc] and board[nr][nc] == word[i]:
                    inter += word[i]
                    vis[nr][nc] = True
                    if solve(inter, nr, nc, word):
                        return True
                    vis[nr][nc] = False
                    inter = inter[:-1]
            else:
                return False

        for r in range(m):
            for c in range(n):
                if board[r][c] == word[0]:
                    vis[r][c] = True
                    if solve(word[0], r, c, word):
                        return True
                    vis[r][c] = False

        return False