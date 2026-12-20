class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res, tmp = [], []
        def comb(i):
            if len(tmp) == k:
                res.append(tmp.copy())
                return
            
            elif i > n:
                return

            tmp.append(i)
            comb(i+1)
            tmp.pop()
            comb(i+1)
        
        comb(1)
        return res