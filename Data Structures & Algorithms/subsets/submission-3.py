class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res, tmp = [], []
        n = len(nums)
        def back(i):
            if i == n:
                res.append(tmp.copy())
                return res
            
            for j in range(2):
                if j:
                    tmp.append(nums[i])
                back(i+1)
                if j:
                    tmp.pop()

        back(0)
        return res