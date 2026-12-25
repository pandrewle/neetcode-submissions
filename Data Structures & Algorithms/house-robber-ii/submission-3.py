class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        return max(self.helper(nums[1:]), self.helper(nums[:-1]))

    def helper(self, nums):
        n = len(nums)  
        rob1, rob2 = 0, 0
        for i in range(n - 1, -1, -1):
            maxCash = max(nums[i] + rob2, rob1)
            rob2 = rob1
            rob1 = maxCash
        return max(rob1, rob2)