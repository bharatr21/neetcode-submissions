class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        vis = set()
        res = 0
        for n in nums:
            if n in vis: continue
            while n - 1 in seen:
                n -= 1
            start = n
            rl = 1
            vis.add(start)
            while start + 1 in seen:
                start += 1
                vis.add(start)
                rl += 1
            res = max(res, rl)
        return res