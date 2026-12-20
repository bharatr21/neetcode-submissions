class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res, tmp = [], []
        def comb(i):
            if len(tmp) == k:
                res.append(tmp.copy())
                return
            
            elif i > n:
                return

            for j in range(i, n+1):
                tmp.append(j)
                comb(j+1)
                tmp.pop()
        
        comb(1)
        return res