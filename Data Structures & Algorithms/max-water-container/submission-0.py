class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        l, r = 0, n - 1
        area = 0
        while l < r:
            cur_area = 0
            if heights[l] <= heights[r]:
                cur_area = heights[l] * (r - l)
                l += 1
            else:
                cur_area = heights[r] * (r - l)
                r -= 1
            area = max(area, cur_area)
        return area