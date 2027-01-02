class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def isValidRow(r):
            seen = set()
            for c in range(9):
                if board[r][c] == '.': continue
                if board[r][c] in seen:
                    return False
                seen.add(board[r][c])
            return True
        
        def isValidCol(c):
            seen = set()
            for r in range(9):
                if board[r][c] == '.': continue
                if board[r][c] in seen:
                    return False
                seen.add(board[r][c])
            return True
        
        def isValidGrid(r, c):
            seen = set()
            for ro in range(3):
                for co in range(3):
                    if board[r * 3 + ro][c * 3 + co] == '.': continue
                    if board[r * 3 + ro][c * 3 + co] in seen:
                        return False
                    seen.add(board[r * 3 + ro][c * 3 + co])
            return True

        for r in range(9):
            if not isValidRow(r): return False
        for c in range(9):
            if not isValidCol(c): return False
        for r in range(3):
            for c in range(3):
                if not isValidGrid(r, c): return False
        return True
        