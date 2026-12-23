class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        start = 0
        end = 0
        window_sum = 0
        count = 0

        while end < len(arr):
            window_sum += arr[end]

            if end - start + 1 == k:
                if window_sum >= threshold*k:
                    count += 1

                window_sum -= arr[start]
                start += 1
            end += 1
        return count
        