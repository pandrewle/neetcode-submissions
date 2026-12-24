from functools import cache
class Solution:
    def rob(self, nums: List[int]) -> int:
        # @cache
        # def dfs(i):
        #     if i >= len(nums):
        #         return 0
        #     return max(nums[i] + dfs(i+2), dfs(i+1))
        # return max(dfs(0), dfs(1))

        # DP Approach
        n = len(nums)
        dp = [0] * (n+3)
        for i in range(n - 1, -1, -1):
            dp[i] = max(nums[i] + dp[i+2], dp[i+1])
        return max(dp[0], dp[1])