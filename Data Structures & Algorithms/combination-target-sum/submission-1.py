class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res, tmp = [], []
        n = len(nums)
        def back(i, target):
            if target == 0:
                res.append(tmp.copy())
                return

            elif i == n or target < 0:
                return
            
            for j in range(i, n):
                tmp.append(nums[j])
                back(j, target - nums[j])
                tmp.pop()
        
        back(0, target)
        return res