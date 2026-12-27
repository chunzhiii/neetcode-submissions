class Solution:
    def rob(self, nums: List[int]) -> int:
        
        def dp(nums):
            prev, cur = 0, 0
            for m in nums:
                prev, cur = cur, max(cur, m + prev)
            return cur
        if len(nums) == 1:
            return nums[0]
        return max(dp(nums[:-1]), dp(nums[1:]))