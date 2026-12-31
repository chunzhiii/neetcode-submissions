from functools import cache

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
        @cache
        def dfs(amount):
            if amount == 0:
                return 0
            if amount < 0:
                return float('inf')
            return min(1 + dfs(amount - coin) for coin in coins)
        
        res = dfs(amount)
        if res != float('inf'):
            return res
        return -1