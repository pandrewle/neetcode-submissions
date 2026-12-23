from functools import cache
class Solution:
    def climbStairs(self, n: int) -> int:
        # @cache
        # def step(s):
        #     if s == n:
        #         print('ho')
        #         return 1
        #     elif s > n:
        #         return 0
        #     return step(s + 1) + step(s + 2)
    
        # return step(0)

        # DP Approach
        dp = [0, 0]
        for i in range(n, -1, -1):
            if i == n:
                dp[0] = 1
            else:
                steps = dp[0] + dp[1]
                dp[1] = dp[0]
                dp[0] = steps
        return dp[0]