class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        start = 0
        end = 0
        window_sum = 0
        max_sum = 0
        freq = {}

        while len(nums) > end:
            window_sum += nums[end]
            freq[nums[end]] = freq.get(nums[end], 0) + 1

            if end - start + 1 == k:
                if len(freq) == k:
                    if window_sum > max_sum:
                        max_sum = window_sum
                window_sum -= nums[start]
                freq[nums[start]] -= 1
                if freq[nums[start]] == 0:
                    del freq[nums[start]]
                start += 1
            end += 1
        return max_sum
        