class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = cur_max = cur_min = nums[0]
        for i in range(1, len(nums)):
            n = nums[i]
            candidates = (n, n * cur_max, n * cur_min)
            cur_max, cur_min = max(candidates), min(candidates)
            res = max(res, cur_max)
        return res