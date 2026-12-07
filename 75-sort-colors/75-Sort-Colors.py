class Solution:
    def sortColors(self, nums: list[int]) -> None:
        left = 0
        right = len(nums) - 1
        i = 0

        while i <= right:
            if nums[i] == 0:
                nums[left], nums[i] = nums[i], nums[left]
                left += 1
                i+=1
            elif nums[i] == 1:
                i+=1
            else:
                nums[i], nums[right] = nums[right],nums[i]
                right -= 1
        """
        Do not return anything, modify nums in-place instead.
        """
        