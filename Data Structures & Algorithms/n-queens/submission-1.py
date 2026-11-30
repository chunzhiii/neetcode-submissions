class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        
        def is_valid(prev, cur_row, cur_col):
            for prev_row, prev_col in enumerate(prev):
                if cur_col == prev_col:
                    return False
                if cur_col == prev_col + (cur_row - prev_row):
                    return False
                if cur_col == prev_col - (cur_row - prev_row):
                    return False
            return True
        
        def build_sol(cur):
            sol = []
            for q in cur:
                temp = ['.'] * n
                temp[q] = 'Q' 
                sol.append(''.join(temp))
            return sol
        
        res = []

        def dfs(index, cur):
            if index == n:
                sol = build_sol(cur)
                res.append(sol)
                return
        
            for cur_col in range(n):
                if is_valid(cur, index, cur_col):
                    dfs(index+1, cur + [cur_col])
        dfs(0, [])
        return res
        