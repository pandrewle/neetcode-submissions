from functools import cache
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # @cache
        # def dfs(total):
        #     if total == amount:
        #         return 0
        #     res = float('inf')
        #     for coin in coins:
        #         if total + coin <= amount:
        #             res = min(res, 1 + dfs(total + coin))
        #     return res
        
        # res = dfs(0)
        # return -1 if res == float('inf') else res

        dp = [amount + 1] * (amount + 1)
        dp[0] = 0

        for a in range(1, amount + 1):
            for coin in coins:
                if a - coin >= 0:                
                    dp[a] = min(dp[a], 1 + dp[a - coin])
        
        return dp[amount] if dp[amount] <= amount else -1
