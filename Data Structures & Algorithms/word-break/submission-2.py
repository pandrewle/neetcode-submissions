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

        # DP Approach (bottom-up):
        # state: dp[i] means whether the substring s[i:] can be segmented
        # transition: choose to start a new substring at end + 1
        # if s[start : end] in dict or continue expanding current substring
        # base case: dp[len(s)] = true (empty string is valid)
        n = len(s)
        dp = [False] * (n + 1)
        dp[-1] = True

        for i in range(n - 1, -1, -1):
            for word in wordDict:
                # dp[i] means whether substring s[i:] can be segmented so
                # s[i:] can be segmented if this segment is in words, and the segment after
                # (which we already checked) is in words (dp[i + len(word)])
                if (i + len(word) <= len(s)) and s[i : i + len(word)] == word:
                    dp[i] = dp[i + len(word)]
                if dp[i]:
                        break
        return dp[0]