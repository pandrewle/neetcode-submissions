from functools import cache
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # @cache
        # def dfs(i):
        #     if i >= len(cost):
        #         return 0
        #     one = dfs(i+1)
        #     two = dfs(i+2)
        #     print(one, two)
        #     return cost[i] + min(one, two)

        # return min(dfs(0), dfs(1))

        # DP Approach
        n = len(cost)
        dp = [0] * (n+2)
        for i in range(n - 1, -1, -1):
            one = dp[i+1]
            two = dp[i+2]
            dp[i] = cost[i] + min(one, two)
        return min(dp[0], dp[1])