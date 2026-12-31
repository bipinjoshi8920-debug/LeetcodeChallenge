class Solution(object):
    def maxArea(self, height):
        left, right = 0, len(height) - 1
        best = 0

        while left < right:
            if height[left] < height[right]:
                area = height[left] * (right - left)
                left += 1
            else:
                area = height[right] * (right - left)
                right -= 1
            best = max(best, area)

        return best