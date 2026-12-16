class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result: list[list[int]] = []

        def solve(i: int, curr: list[int])->None:
            if i == len(nums):
                result.append(curr)
                return
            
            solve(i+1, curr)
            solve(i+1, curr + [nums[i]])
        
        solve(0, [])
        return result


        