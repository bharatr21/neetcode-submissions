class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        l, r = 0, n - 1
        pre, suf = [0] * n, [0] * n
        res = 0
        pre[0] = 0
        suf[n-1] = 0
        for i in range(1, n):
            pre[i] = max(pre[i-1], height[i-1])
        for i in range(n-2, -1, -1):
            suf[i] = max(suf[i+1], height[i+1])
        for i in range(n):
            res += max(0, min(pre[i], suf[i]) - height[i])
        return res