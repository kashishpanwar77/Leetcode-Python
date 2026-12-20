class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        result = []

        def backtrack(idx: int) -> None:
            if idx == len(nums):
                result.append(nums[:])
                return 
            
            seen = set()
            for i in range(idx, len(nums)):
                if nums[i] in seen:
                    continue
                seen.add(nums[i])

                nums[idx], nums[i] = nums[i], nums[idx]
                backtrack(idx+1)
                nums[idx], nums[i] = nums[i], nums[idx]
            
        backtrack(0)
        return result

        