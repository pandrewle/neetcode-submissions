class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # DP (top down approach w/ memoization)
        # self.cache = [[-1] * n for _ in range(m)]
        # def dfs(x, y):
        #     if x == m - 1 and y == n - 1:
        #         return 1
        #     if x > m - 1 or y > n - 1:
        #         return 0
        #     if self.cache[x][y] != -1:
        #         return self.cache[x][y]
        #     res_x = dfs(x + 1, y)
        #     res_y = dfs(x, y + 1)
        #     self.cache[x][y] = res_x + res_y
        #     return self.cache[x][y]

        # return dfs(0, 0)

        # DP (bottom up approach)
        # state: dp[x][y] should tell us the # of unique paths from x, y to m-1, n-1
        # transition: dp[x][y] = dp[x + 1][y] + dp[x][y + 1] if they aren't 0
        # base case: dp[m-1][n-1] = 1
        dp = [[0] * n for _ in range(m)]
        dp[m - 1][n - 1] = 1
        for x in range(m - 1, -1, -1):
            for y in range(n - 1, -1, -1):
                if x + 1 < m:
                    dp[x][y] += dp[x + 1][y]
                if y + 1 < n:
                    dp[x][y] += dp[x][y + 1]

        return dp[0][0]