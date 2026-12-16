class Solution:
    def myPow(self, x: float, n: int) -> float:
        def solve(base: float, exp: int) -> float:
            if exp == 0:
                return 1.0
            if base == 0:
                return 0.0

            half = solve(base, exp // 2)
            if exp % 2 == 0:
                return half * half
            else:
                return half * half * base

        res = solve(x, abs(n))
        return res if n >= 0 else 1 / res
        