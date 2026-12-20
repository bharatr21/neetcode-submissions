class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res, tmp = [], []
        n = len(nums)
        vis = [False] * n
        def back():
            if len(tmp) == n:
                res.append(tmp.copy())
                return
            
            for i in range(n):
                if not vis[i]:
                    tmp.append(nums[i])
                    vis[i] = True
                    back()
                    tmp.pop()
                    vis[i] = False
            
        back()
        return res