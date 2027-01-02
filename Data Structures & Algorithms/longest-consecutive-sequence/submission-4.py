class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        res = 0
        for n in seen:
            if n - 1 in seen: continue
            start = n
            rl = 1
            while start + 1 in seen:
                start += 1
                rl += 1
            res = max(res, rl)
        return res