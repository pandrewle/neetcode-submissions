class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        """
        brute force: To find the longest increasing subsequence, we consider each element and decide
        whether to include it. We can only include an element if it's larger than the previous one in
        our subsequence. This gives us two choices at each step: skip the current element or include it
        (if valid). We explore all possibilities recursively and return the maximum length found.

        dp approach:
        - state: dp[i] tells us length of LIS from nums[i]
        - transition: from j...n for j > i: dp[i] = max(dp[i], dp[j] + 1)
        if nums[i] < nums[j] else dp[i] = 1
            * if nums[i] < nums[j] that means the LIS from i extends the LIS at j
              since nums[i] will also be less than all increasing numbers in the LIS at j
        - base case: last element in nums has no values after it, LIS is 1 (itself)
        """ 
        # TC: O(n^2), SC: O(n)
        # n = len(nums)
        # dp = [1] * n
        # res = 0
        # for i in range(n - 1, -1, - 1):
        #     for j in range(i + 1, n):
        #         if nums[i] < nums[j]:
        #             dp[i] = max(dp[i], dp[j] + 1)
        #     res = max(res, dp[i])

        # return res

        # dp with binary search (TC: O(nlogn), SC: O(n))
        from bisect import bisect_left

        dp = []
        dp.append(nums[0])

        LIS = 1
        for i in range(1, len(nums)):
            if dp[-1] < nums[i]:
                dp.append(nums[i])
                LIS += 1
                continue

            idx = bisect_left(dp, nums[i])
            dp[idx] = nums[i]
        
        return LIS      