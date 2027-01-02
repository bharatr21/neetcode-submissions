class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        res = 0
        cur_min = float("inf")
        for i in range(n):
            cur_min = min(cur_min, prices[i])
            res = max(res, prices[i] - cur_min)
        return res