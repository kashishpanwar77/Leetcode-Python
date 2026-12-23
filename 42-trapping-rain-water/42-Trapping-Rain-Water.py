class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        left = 0
        right = n-1
        total_unit_water = 0
        left_max = 0
        right_max = 0

        while left < right:
            if height[left] < height[right]:
                left_max = max(left_max, height[left])
                total_unit_water += left_max - height[left]
                left += 1
            else:
                right_max = max(right_max, height[right])
                total_unit_water += right_max - height[right]
                right -= 1
        return total_unit_water

        