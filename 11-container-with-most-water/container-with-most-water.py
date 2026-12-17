class Solution:
    def maxArea(self, height: list[int]) -> int:
        l, r = 0, len(height) - 1
        max_water = 0
        while l < r:
            area = min(height[l], height[r]) * (r - l)
            if area > max_water:
                max_water = area
            if height[l] < height[r]:
                l += 1
            else:
                r -= 1
        return max_water