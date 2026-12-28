class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        start = 0
        end = 0
        longest_count = 0
        zero_count = 0

        while len(nums) > end:
            if nums[end] == 0:
                zero_count += 1

            while zero_count > k:
                if nums[start] == 0:
                    zero_count -= 1
                start += 1

            longest_count = max(longest_count, end - start + 1)
            end += 1
        return longest_count

        