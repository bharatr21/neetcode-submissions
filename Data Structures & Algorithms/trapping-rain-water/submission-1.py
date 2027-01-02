class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        lmax, rmax = 0, 0
        l, r = 0, n - 1
        res = 0
        while l < r:
            if height[l] <= height[r]:
                lmax = max(lmax, height[l])
                res += max(0, lmax - height[l])
                l += 1
            else:
                rmax = max(rmax, height[r])
                res += max(0, rmax - height[r])
                r -= 1
        return res