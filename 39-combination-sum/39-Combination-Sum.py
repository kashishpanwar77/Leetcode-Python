class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        result = []

        def solve(i: int, remaining: int, curr: list[int]):
            if remaining == 0:
                result.append(curr)
                return

            if i == len(candidates) or remaining < 0:
                return 

            solve(i, remaining - candidates[i], curr + [candidates[i]])

            solve(i+1, remaining, curr)

        solve(0, target, [])
        return result
        