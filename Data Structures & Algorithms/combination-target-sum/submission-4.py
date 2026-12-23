class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res, tmp = [], []
        n = len(nums)
        def back(i, target):
            if target == 0:
                res.append(tmp.copy())
                return res

            elif i == n or target < 0:
                return

            for j in range(2):
                if j:
                    tmp.append(nums[i])
                    back(i, target - nums[i])
                    tmp.pop()
                else:
                    back(i+1, target)
        
        back(0, target)
        return res