class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res, tmp = [], []
        def par(open, close):
            if open == close and close == n:
                res.append("".join(tmp))
                return
            elif (close > open) or (open + close > 2 * n):
                return
            tmp.append("(")
            par(open+1, close)
            tmp.pop()
            tmp.append(")")
            par(open, close+1)
            tmp.pop()

        par(0, 0)
        return res
