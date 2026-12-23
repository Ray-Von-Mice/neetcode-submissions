class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # two ptr, shift smaller height, if equal, shift right
        n = len(heights)
        if n == 2:
            return min(heights)
        l, r = 0, n - 1
        res = 0
        while l < r:
            area = min(heights[l], heights[r]) * (r - l)
            res = max(area, res)
            if heights[l] < heights[r]:
                l += 1
            elif heights[l] > heights[r]:
                r -= 1
            else:
                r -= 1
        return res