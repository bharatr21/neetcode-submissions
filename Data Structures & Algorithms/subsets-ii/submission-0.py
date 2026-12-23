class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res, tmp = [], []
        def back(i):
            if i == n:
                res.append(tmp.copy())
                return
            if i > n:
                return
            
            tmp.append(nums[i])
            back(i+1)
            tmp.pop()
            while i + 1 < n and nums[i] == nums[i+1]:
                i += 1
            back(i+1)
        
        back(0)
        return res