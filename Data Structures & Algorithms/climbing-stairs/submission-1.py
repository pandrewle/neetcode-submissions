from functools import cache
class Solution:
    def climbStairs(self, n: int) -> int:
        self.res = 0
        @cache
        def step(s):
            if s == n:
                print('ho')
                return 1
            elif s > n:
                return 0
            return step(s + 1) + step(s + 2)
    
        return step(0)