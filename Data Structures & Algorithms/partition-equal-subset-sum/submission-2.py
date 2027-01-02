class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # DP (top down approach w/ memoization)
        # totalSum = sum(nums)
        # if totalSum % 2 != 0:
        #     return False

        # target = totalSum // 2
        # self.cache = [[-1] * (target + 1) for _ in range(len(nums))]
        # def dfs(i, target):
        #     if target == 0:
        #         return True 
        #     elif i >= len(nums) or target < 0:
        #         return False
        #     if self.cache[i][target] != -1:
        #         return self.cache[i][target]
        #     self.cache[i][target] = dfs(i + 1, target - nums[i]) or dfs(i + 1, target)
        #     return self.cache[i][target]
        
        # return dfs(0, totalSum // 2)

        # DP (bottom up approach)
        totalSum = sum(nums)
        if totalSum % 2 != 0:
            return False

        target = totalSum // 2
        dp = set()
        dp.add(0)
        for num in nums:
            next_dp = set()
            for t in dp:
                if num + t == target:
                    return True
                next_dp.add(num + t)
                next_dp.add(t)
            dp = next_dp

        return False

