class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res, tmp = [], []
        n = len(candidates)
        candidates.sort()
        def back(i, target):
            if target == 0:
                res.append(tmp.copy())
                return
            
            elif target < 0 or i == n:
                return
            

            tmp.append(candidates[i])
            back(i + 1, target - candidates[i])
            tmp.pop()
            while i + 1 < n and candidates[i] == candidates[i+1]: 
                i += 1
            back(i + 1, target)

        back(0, target)
        return res