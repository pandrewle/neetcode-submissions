from functools import cache
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        @cache
        def dfs(i):
            if i >= len(cost):
                return 0
            one = dfs(i+1)
            two = dfs(i+2)
            print(one, two)
            return cost[i] + min(one, two)

        return min(dfs(0), dfs(1))