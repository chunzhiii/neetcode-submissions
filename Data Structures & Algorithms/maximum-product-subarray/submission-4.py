from functools import cache
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        self.best = float('-inf')
        @cache
        def dfs(i):
            if i == n:
                return 1, 1
            prev_max, prev_min = dfs(i+1)
            cur_max = max(nums[i], nums[i] * prev_max, nums[i] * prev_min)
            cur_min = min(nums[i], nums[i] * prev_max, nums[i] * prev_min)
            self.best = max(cur_max, self.best)
            return cur_max, cur_min
        dfs(0)
        return self.best