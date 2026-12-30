from functools import cache
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # self.words = set(wordDict)
        # @cache
        # def dfs(start, end):
        #     if start == len(s):
        #         return True
        #     elif end == len(s):
        #         return False
        #     if s[start : end + 1] in self.words:
        #         if dfs(end + 1, end + 1):
        #             return True
        #     return dfs(start, end + 1)
        
        # return dfs(0, 0)

        # DP Approach:
        # state: start of substring, end of substring
        # transition: choose to start a new substring at end + 1
        # if s[start : end] in dict or continue expanding current substring
        # base case: start of substring at len(s) is True
        words = set(wordDict)
        n = len(s)
        dp = [False] * (n + 1)
        dp[-1] = True

        for i in range(n - 1, -1, -1):
            for end in range(i, n):
                if dp[end + 1] and s[i : end + 1] in words:
                    dp[i] = True
        return dp[0]


