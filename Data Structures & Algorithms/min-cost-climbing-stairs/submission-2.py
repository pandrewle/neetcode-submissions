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

        # Time complexity: O(2^n)
        # Space complexity: O(n)

        # DP Approach
        # n = len(cost)
        # dp = [0] * (n+2)
        # for i in range(n - 1, -1, -1):
        #     one = dp[i+1]
        #     two = dp[i+2]
        #     dp[i] = cost[i] + min(one, two)
        # return min(dp[0], dp[1])

        # Time complexity: O(n)
        # Space complexity: O(n)

        # DP Approach (space optimized)
        n = len(cost)
        step1 = 0
        step2 = 0
        for i in range(n - 1, -1, -1):
            curr = cost[i] + min(step1, step2)
            step2 = step1
            step1 = curr
        return min(step1, step2)

        # Time complexity: O(n)
        # Space complexity: O(1)