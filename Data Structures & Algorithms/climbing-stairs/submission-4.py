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
        one, two = 1, 1
        for i in range(n-1):
                tmp = one + two
                two = one
                one = tmp
        return one