class Solution:
    def valid(self, board: List[List[str]], r: int, c: int) -> bool:
        n = len(board)
        for i in range(n):
            if board[i][c] == 'Q' and i != r: return False
        for i in range(n):
            if board[r][i] == 'Q' and i != c: return False
        i, j = r, c
        while i < n and j < n:
            if board[i][j] == 'Q':
                if i != r and j != c: return False
            i, j = i+1, j+1
        i, j = r, c
        while i >= 0 and j >= 0:
            if board[i][j] == 'Q':
                if i != r and j != c: return False
            i, j = i-1, j-1
        i, j = r, c
        while i < n and j >= 0:
            if board[i][j] == 'Q':
                if i != r and j != c: return False
            i, j = i+1, j-1
        i, j = r, c
        while i >= 0 and j < n:
            if board[i][j] == 'Q':
                if i != r and j != c: return False
            i, j = i-1, j+1

        return True


    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [['.' for _ in range(n)] for _ in range(n)]
        res = []
        def dfs(r: int):
            if r == n:
                res.append(["".join(board[i][:]) for i in range(n)])
                return
            
            for c in range(n):
                if self.valid(board, r, c):
                    board[r][c] = 'Q'
                    dfs(r+1)
                    board[r][c] = '.'
        
        dfs(0)
        return res
            
