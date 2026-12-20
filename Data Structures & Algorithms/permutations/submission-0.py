class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res, tmp = [], []
        n = len(nums)
        def back():
            if len(tmp) == n:
                res.append(tmp.copy())
                return
            
            for i in range(n):
                if nums[i] not in tmp:
                    tmp.append(nums[i])
                    back()
                    tmp.pop()
            
        back()
        return res