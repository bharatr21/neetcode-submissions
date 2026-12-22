def isPal(s: str) -> bool:
    if len(s) == 1: return True
    i, j = 0, len(s) - 1
    while i <= j:
        if s[i] != s[j]: return False
        i, j = i + 1, j - 1 
    return True

class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res, tmp = [], []
        n = len(s)
        def part(i):
            if i == n:
                res.append(tmp.copy())
                return

            for j in range(i, n):
                if isPal(s[i:j+1]):
                   tmp.append(s[i:j+1])
                   part(j+1)
                   tmp.pop()

        part(0)
        return res