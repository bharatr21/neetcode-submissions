class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, n in enumerate(nums):
            if (target - n) in seen:
                return [i, seen[target - n]] if i < seen[target - n] else [seen[target - n], i]
            seen[n] = i