class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}

        def ways(k):
            if k <= 2:
                return k
            if k not in memo:
                memo[k] = ways(k - 1) + ways(k - 2)
            return memo[k]

        return ways(n)

            
