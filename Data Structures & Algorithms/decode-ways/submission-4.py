class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        look_up = {}
        def dfs(prev_i, cur_i):
            if (prev_i, cur_i) in look_up:
                return look_up[(prev_i, cur_i)]
            if cur_i >= n:
                return 0
            temp = s[prev_i + 1: prev_i + 1 + cur_i - prev_i]
            num = int(temp)
            if cur_i - prev_i == 2 and num < 10:
                return 0
            if num == 0 or num > 26:
                return 0
            if cur_i == n - 1:
                return 1
            
            res = dfs(cur_i, cur_i + 1) + dfs(cur_i, cur_i + 2)
            look_up[(prev_i, cur_i)] = res
            return res
        return dfs(-1, 0) + dfs(-1, 1)