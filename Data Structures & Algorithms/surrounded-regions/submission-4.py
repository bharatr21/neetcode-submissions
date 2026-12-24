class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m, n = len(board), len(board[0])
        reach = set()
        q = deque()
        for r in range(m):
            if board[r][0] == 'O':
                # reach.add((r, 0))
                q.append((r, 0))
            if board[r][n-1] == 'O':
                # reach.add((r, n-1))
                q.append((r, n-1))
        for c in range(n):
            if board[0][c] == 'O':
                # reach.add((0, c))
                q.append((0, c))
            if board[m-1][c] == 'O':
                # reach.add((m-1, c))
                q.append((m-1, c))
        dirs = ((0, 1), (0, -1), (1, 0), (-1, 0))

        while q:
            r, c = q.popleft()
            if (0 <= r < m and 0 <= c < n) and (r, c) not in reach and board[r][c] == 'O':
                reach.add((r, c))
                for i in range(4):
                    nr, nc = r + dirs[i][0], c + dirs[i][1]
                    q.append((nr, nc))

        for r in range(m):
            for c in range(n):
                if board[r][c] == 'O' and (r, c) in reach:
                    pass
                else:
                    board[r][c] = 'X'
