def xorsum(nums: List[int]) -> int:
    ans = 0
    for n in nums:
        ans = ans ^ n
    return ans

class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        res, sub = [], []
        n = len(nums)
        def subsets(i):
            if i == n:
                res.append(sub.copy())
                return

            sub.append(nums[i])
            subsets(i+1)
            sub.pop()
            subsets(i+1)
        
        subsets(0)
        total = sum((xorsum(item) for item in res))
        return total
